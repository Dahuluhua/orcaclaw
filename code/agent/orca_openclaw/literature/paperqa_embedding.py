from __future__ import annotations

from typing import Any


def build_local_embedding_model(configured_name: str) -> Any:
    """Build PaperQA's local SentenceTransformer with offline loading enforced."""
    from lmi.embeddings import SentenceTransformerEmbeddingModel

    name = str(configured_name or "").strip()
    if name.startswith("st-"):
        name = name[3:]
    if not name:
        raise ValueError("PaperQA embedding model name is required.")
    return SentenceTransformerEmbeddingModel(
        name=name,
        local_files_only=True,
        config={"batch_size": 32, "device": "cpu"},
    )
