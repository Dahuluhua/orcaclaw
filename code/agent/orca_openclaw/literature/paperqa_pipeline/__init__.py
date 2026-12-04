"""PaperQA ingest/query pipeline backend used by OpenClaw literature tools."""

from .common import LibraryPaths, resolve_library, ensure_library_dirs

__all__ = ["LibraryPaths", "resolve_library", "ensure_library_dirs"]
