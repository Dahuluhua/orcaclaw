from __future__ import annotations

from pathlib import Path


class PromptLoader:
    def __init__(self, prompt_dir: str, prompt_profile: str = "", software_name: str = "") -> None:
        self.prompt_dir = Path(prompt_dir)
        self.prompt_profile = (prompt_profile or "").strip()
        self.software_name = (software_name or "").strip()
        # Prompt files are immutable during one run. Local extraction can issue
        # thousands of LLM calls, so avoid repeated filesystem reads.
        self._file_cache: dict[Path, str] = {}
        self._prompt_cache: dict[str, str] = {}

    def _read_if_exists(self, path: Path) -> str:
        if path in self._file_cache:
            return self._file_cache[path]
        value = path.read_text(encoding="utf-8") if path.exists() else ""
        self._file_cache[path] = value
        return value

    def load(self, name: str) -> str:
        if name in self._prompt_cache:
            return self._prompt_cache[name]
        parts: list[str] = []
        meta = self._read_if_exists(self.prompt_dir / "meta.md")
        if meta:
            parts.append(meta)

        if self.prompt_profile:
            profile_dir = self.prompt_dir / "profiles" / self.prompt_profile
            profile_meta = self._read_if_exists(profile_dir / "meta.md")
            if profile_meta:
                parts.append(profile_meta)

        task_prompt = self._read_if_exists(self.prompt_dir / f"{name}.md")
        if not task_prompt:
            raise FileNotFoundError(f"Prompt 文件不存在: {self.prompt_dir / f'{name}.md'}")
        parts.append(task_prompt)

        if self.prompt_profile:
            profile_task = self._read_if_exists(self.prompt_dir / "profiles" / self.prompt_profile / f"{name}.md")
            if profile_task:
                parts.append(profile_task)

        prompt = "\n\n".join(p.strip() for p in parts if p and p.strip())
        if self.software_name:
            prompt += f"\n\nCurrent software manual context: {self.software_name}."
        self._prompt_cache[name] = prompt
        return prompt
