"""Load the archived manual sections and preserve their heading hierarchy."""
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
import zipfile
from typing import Any

@dataclass
class SimpleDocument:
    page_content: str
    metadata: dict[str, Any] = field(default_factory=dict)

def load_documents(root_directory: str, limit_docs: int = 0) -> list[SimpleDocument]:
    root = Path(root_directory).expanduser().resolve()
    if root.is_file() and zipfile.is_zipfile(root):
        with zipfile.ZipFile(root) as archive:
            names = sorted(n for n in archive.namelist() if n.endswith('.md'))
            if not names:
                raise ValueError(f"No Markdown manual sections found in {root}")
            if limit_docs > 0:
                names = names[:limit_docs]
            documents = []
            for name in names:
                path = PurePosixPath(name)
                # The distributed archive has one enclosing corpus directory.
                headings = path.parent.parts[1:]
                documents.append(SimpleDocument(archive.read(name).decode('utf-8-sig'), {
                    "title": "ORCA_manual_6_1_0",
                    "header_1": headings[0] if headings else "",
                    "header_2": headings[1] if len(headings) >= 2 else "",
                    "header_3": headings[2] if len(headings) >= 3 else "",
                    "file_path": f"{root}!/{name}", "file_name": path.name,
                }))
            return documents
    if not root.is_dir():
        raise FileNotFoundError(f"Manual section directory does not exist: {root}")
    files = sorted(root.rglob("*.md"))
    if not files:
        raise ValueError(f"No Markdown manual sections found in {root}")
    if limit_docs > 0:
        files = files[:limit_docs]
    documents = []
    for path in files:
        headings = path.parent.relative_to(root).parts
        documents.append(SimpleDocument(path.read_text(encoding="utf-8-sig"), {
            "title": "ORCA_manual_6_1_0",
            "header_1": headings[0] if headings else "",
            "header_2": headings[1] if len(headings) >= 2 else "",
            "header_3": headings[2] if len(headings) >= 3 else "",
            "file_path": str(path), "file_name": path.name,
        }))
    return documents
