from __future__ import annotations

import array
import hashlib
import json
import os
import sqlite3
import threading
import time
from pathlib import Path
from typing import Optional, TypeVar


from pydantic import BaseModel

from orca_kg.config import DemoConfig
from orca_kg.prompt_loader import PromptLoader
from orca_kg.progress import create_progress

ModelT = TypeVar("ModelT", bound=BaseModel)


class OpenAILLMClient:
    def __init__(self, cfg: DemoConfig) -> None:
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise ImportError("请先执行: pip install -r requirements.txt") from exc

        api_key = cfg.openai_api_key or os.getenv("OPENAI_API_KEY", "")
        if not api_key:
            raise ValueError("USE_LLM=true 时必须设置 OPENAI_API_KEY")

        self.client = OpenAI(api_key=api_key)
        self.model = cfg.llm_model
        self.max_chars = cfg.llm_max_chars
        self.software_name = cfg.software_name
        self.prompt_profile = cfg.prompt_profile
        self.prompt_loader = PromptLoader(cfg.prompt_dir, cfg.prompt_profile, cfg.software_name)
        self.enable_section_segment_parallel = getattr(cfg, "enable_section_segment_parallel", True)
        self.section_segment_parallel_min_segments = getattr(cfg, "section_segment_parallel_min_segments", 2)
        self.section_segment_max_workers = getattr(cfg, "section_segment_max_workers", 2)
        self.section_segment_target_chars = getattr(cfg, "section_segment_target_chars", 6800)
        self.section_segment_overlap_chars = getattr(cfg, "section_segment_overlap_chars", 800)
        self.section_segment_log_progress = getattr(cfg, "section_segment_log_progress", True)
        self.enable_block_aware_profile = getattr(cfg, "enable_block_aware_profile", True)
        self.enable_profile_guided_global_budget = getattr(cfg, "enable_profile_guided_global_budget", True)
        self._embedding_cache: dict[tuple[str, str, int | None], list[float]] = {}
        self.embedding_batch_size = max(1, int(getattr(cfg, "embedding_batch_size", 128) or 128))
        self.embedding_batch_max_chars = max(0, int(getattr(cfg, "embedding_batch_max_chars", 0) or 0))
        self.embedding_diagnostics_max_batches = max(0, int(getattr(cfg, "embedding_diagnostics_max_batches", 12) or 12))
        self.enable_embedding_disk_cache = bool(getattr(cfg, "enable_embedding_disk_cache", True))
        self.embedding_disk_cache_flush_every = max(1, int(getattr(cfg, "embedding_disk_cache_flush_every", 256) or 256))
        self.embedding_disk_cache_path = self._resolve_embedding_disk_cache_path(cfg)
        self._embedding_disk_conn: sqlite3.Connection | None = None
        # Local extraction may call embed_texts from parallel worker threads.
        # The shared SQLite disk-cache connection must therefore allow cross-thread
        # use and be serialized with a lock.
        self._embedding_disk_lock = threading.RLock()
        self._embedding_disk_pending_writes = 0
        if self.enable_embedding_disk_cache:
            self._init_embedding_disk_cache()
        self._last_embedding_diagnostics: dict | None = None
        self._embedding_diagnostics_history: list[dict] = []
        self._last_local_build_profile: dict | None = None
        self._last_source_omission_report: dict | None = None
        self.compact_llm_json_payload = bool(getattr(cfg, "compact_llm_json_payload", True))


    def _resolve_embedding_disk_cache_path(self, cfg: DemoConfig) -> str:
        explicit = str(getattr(cfg, "embedding_disk_cache_path", "") or "").strip()
        if explicit:
            return explicit
        base = Path(str(getattr(cfg, "cache_dir", "") or "").strip() or Path(str(getattr(cfg, "output_dir", "outputs"))) / "cache")
        namespace = str(getattr(cfg, "graph_namespace", "default") or "default").replace(os.sep, "_")
        tag = str(getattr(cfg, "cache_tag", "default") or "default").replace(os.sep, "_")
        return str(base / namespace / tag / "embedding_cache.sqlite3")

    def _init_embedding_disk_cache(self) -> None:
        path = Path(self.embedding_disk_cache_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(path), check_same_thread=False)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS embeddings ("
            "model TEXT NOT NULL, "
            "dimensions INTEGER NOT NULL, "
            "text_hash TEXT NOT NULL, "
            "vector BLOB NOT NULL, "
            "vector_len INTEGER NOT NULL, "
            "created_at REAL NOT NULL, "
            "PRIMARY KEY(model, dimensions, text_hash)"
            ")"
        )
        self._embedding_disk_conn = conn

    @staticmethod
    def _embedding_text_hash(text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    @staticmethod
    def _pack_embedding_vector(vec: list[float]) -> bytes:
        arr = array.array("f", (float(x) for x in vec))
        return arr.tobytes()

    @staticmethod
    def _unpack_embedding_vector(blob: bytes, vector_len: int) -> list[float]:
        arr = array.array("f")
        arr.frombytes(blob)
        if vector_len and len(arr) != vector_len:
            return []
        return [float(x) for x in arr]

    def _get_disk_embedding(self, model_name: str, dimensions: int | None, text: str) -> list[float] | None:
        conn = self._embedding_disk_conn
        if conn is None:
            return None
        dims_key = int(dimensions or 0)
        text_hash = self._embedding_text_hash(text)
        with self._embedding_disk_lock:
            row = conn.execute(
                "SELECT vector, vector_len FROM embeddings WHERE model=? AND dimensions=? AND text_hash=?",
                (model_name, dims_key, text_hash),
            ).fetchone()
        if not row:
            return None
        vec = self._unpack_embedding_vector(row[0], int(row[1]))
        return vec or None

    def _put_disk_embedding(self, model_name: str, dimensions: int | None, text: str, vec: list[float]) -> None:
        conn = self._embedding_disk_conn
        if conn is None:
            return
        dims_key = int(dimensions or 0)
        text_hash = self._embedding_text_hash(text)
        with self._embedding_disk_lock:
            conn.execute(
                "INSERT OR REPLACE INTO embeddings(model, dimensions, text_hash, vector, vector_len, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (model_name, dims_key, text_hash, self._pack_embedding_vector(vec), len(vec), time.time()),
            )
            self._embedding_disk_pending_writes += 1
            if self._embedding_disk_pending_writes >= self.embedding_disk_cache_flush_every:
                conn.commit()
                self._embedding_disk_pending_writes = 0

    def _flush_embedding_disk_cache(self) -> None:
        conn = self._embedding_disk_conn
        if conn is None:
            return
        with self._embedding_disk_lock:
            if self._embedding_disk_pending_writes:
                conn.commit()
                self._embedding_disk_pending_writes = 0

    def complete_structured(self, prompt_name: str, payload: dict, response_model: type[ModelT]) -> Optional[ModelT]:
        system_prompt = self.prompt_loader.load(prompt_name)
        if self.compact_llm_json_payload:
            user_content = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        else:
            user_content = json.dumps(payload, ensure_ascii=False, indent=2)

        completion = self.client.chat.completions.parse(
            model=self.model,
            temperature=0,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
            response_format=response_model,
        )
        message = completion.choices[0].message
        return message.parsed if message.parsed else None
    def embed_texts(
        self,
        texts: list[str],
        model: str | None = None,
        dimensions: int | None = None,
        progress_desc: str | None = None,
        show_progress: bool = False,
    ) -> list[list[float]]:
        clean = [t.replace("\n", " ").strip() if t else "" for t in texts]
        if not clean:
            self._last_embedding_diagnostics = {
                "progress_desc": progress_desc or "Embedding",
                "requested": 0,
                "cache_hits": 0,
                "missing": 0,
                "batch_count": 0,
                "batches": [],
            }
            return []
        model_name = model or "text-embedding-3-large"
        keys = [(model_name, text, dimensions) for text in clean]
        cached: dict[int, list[float]] = {}
        missing_positions: list[int] = []
        missing_texts: list[str] = []
        memory_cache_hits = 0
        disk_cache_hits = 0
        for idx, key in enumerate(keys):
            if key in self._embedding_cache:
                cached[idx] = self._embedding_cache[key]
                memory_cache_hits += 1
                continue
            disk_vec = self._get_disk_embedding(model_name, dimensions, clean[idx]) if self.enable_embedding_disk_cache else None
            if disk_vec is not None:
                self._embedding_cache[key] = disk_vec
                cached[idx] = disk_vec
                disk_cache_hits += 1
                continue
            missing_positions.append(idx)
            missing_texts.append(clean[idx])

        item_batch_size = max(1, int(getattr(self, "embedding_batch_size", 128) or 128))
        max_chars = max(0, int(getattr(self, "embedding_batch_max_chars", 0) or 0))

        batches: list[tuple[int, int, list[str]]] = []
        start = 0
        while start < len(missing_texts):
            end = start
            char_total = 0
            while end < len(missing_texts) and (end - start) < item_batch_size:
                next_len = len(missing_texts[end])
                if end > start and max_chars > 0 and char_total + next_len > max_chars:
                    break
                char_total += next_len
                end += 1
            if end == start:
                end += 1
            batches.append((start, end, missing_texts[start:end]))
            start = end

        diag_batches: list[dict] = []
        batch_latencies: list[float] = []
        batch_total_chars: list[int] = []
        batch_max_chars: list[int] = []
        if missing_texts:
            with create_progress(len(batches), desc=(progress_desc or "Embedding"), enabled=show_progress, unit="batch") as progress:
                for batch_index, (start, end, batch) in enumerate(batches):
                    kwargs = {"input": batch, "model": model_name}
                    if dimensions:
                        kwargs["dimensions"] = dimensions
                    chars = [len(t) for t in batch]
                    total_chars = sum(chars)
                    max_batch_chars = max(chars) if chars else 0
                    t0 = time.perf_counter()
                    response = self.client.embeddings.create(**kwargs)
                    elapsed = time.perf_counter() - t0
                    vectors = [item.embedding for item in response.data]
                    for offset, vec in enumerate(vectors):
                        pos = missing_positions[start + offset]
                        key = keys[pos]
                        self._embedding_cache[key] = vec
                        cached[pos] = vec
                        if self.enable_embedding_disk_cache:
                            self._put_disk_embedding(model_name, dimensions, clean[pos], vec)
                    self._flush_embedding_disk_cache()
                    batch_latencies.append(elapsed)
                    batch_total_chars.append(total_chars)
                    batch_max_chars.append(max_batch_chars)
                    diag_batches.append({
                        "batch_index": batch_index,
                        "items": len(batch),
                        "total_chars": total_chars,
                        "max_chars": max_batch_chars,
                        "avg_chars": round(total_chars / max(1, len(batch)), 2),
                        "latency_sec": round(elapsed, 3),
                    })
                    progress.update(1)

        slowest = sorted(diag_batches, key=lambda item: float(item.get("latency_sec", 0.0)), reverse=True)[: max(0, self.embedding_diagnostics_max_batches)]
        heaviest = sorted(diag_batches, key=lambda item: int(item.get("total_chars", 0)), reverse=True)[: max(0, self.embedding_diagnostics_max_batches)]
        diagnostics = {
            "progress_desc": progress_desc or "Embedding",
            "model": model_name,
            "dimensions": dimensions,
            "requested": len(clean),
            "cache_hits": len(cached) - len(missing_texts),
            "memory_cache_hits": memory_cache_hits,
            "disk_cache_hits": disk_cache_hits,
            "missing": len(missing_texts),
            "embedding_disk_cache_enabled": bool(self.enable_embedding_disk_cache),
            "embedding_disk_cache_path": self.embedding_disk_cache_path if self.enable_embedding_disk_cache else "",
            "batch_size_limit": item_batch_size,
            "batch_max_chars_limit": max_chars,
            "batch_count": len(batches),
            "latency_total_sec": round(sum(batch_latencies), 3),
            "latency_max_sec": round(max(batch_latencies), 3) if batch_latencies else 0.0,
            "batch_total_chars_max": max(batch_total_chars) if batch_total_chars else 0,
            "batch_max_chars_max": max(batch_max_chars) if batch_max_chars else 0,
            "slowest_batches": slowest,
            "heaviest_batches": heaviest,
        }
        self._last_embedding_diagnostics = diagnostics
        self._embedding_diagnostics_history.append(diagnostics)
        if len(self._embedding_diagnostics_history) > 20:
            self._embedding_diagnostics_history = self._embedding_diagnostics_history[-20:]
        return [cached[i] for i in range(len(clean))]

