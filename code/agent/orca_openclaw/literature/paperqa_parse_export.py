from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any


def parsed_text_pages(parsed_text: Any) -> list[tuple[str, str]]:
    """Return PaperQA ``ParsedText`` content as ordered page/text pairs."""
    content = parsed_text.content
    if isinstance(content, str):
        return [("1", content)]
    if isinstance(content, list):
        return [(str(index), text) for index, text in enumerate(content, start=1)]
    pages: list[tuple[str, str]] = []
    for page, value in content.items():
        text = value if isinstance(value, str) else value[0]
        pages.append((str(page), str(text or "")))
    return sorted(pages, key=lambda item: (int(item[0]) if item[0].isdigit() else 10**9, item[0]))


def _pdf_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _write_page_text_projection(pdf_path: Path, parsed_text: Any) -> None:
    """Export the existing PaperQA page text as a human-readable sidecar."""
    pdf_sha256 = _pdf_sha256(pdf_path)
    output_dir = pdf_path.parent.parent / "state" / "parsed_pages"
    output_path = output_dir / f"{pdf_path.stem}_{pdf_sha256[:16]}.md"
    sections = [
        f"# Parsed page text: {pdf_path.name}",
        f"PDF SHA-256: `{pdf_sha256}`",
        "This is a page-preserving text projection from PaperQA's PDF parser, not native Markdown.",
    ]
    for page, text in parsed_text_pages(parsed_text):
        sections.extend([f"## Page {page}", text.strip()])
    output_dir.mkdir(parents=True, exist_ok=True)
    temporary = output_path.with_suffix(".md.tmp")
    temporary.write_text("\n\n".join(sections).rstrip() + "\n", encoding="utf-8")
    temporary.replace(output_path)


def parse_pdf_with_page_export(path: str | Path, **kwargs: Any) -> Any:
    """Use PaperQA's parser unchanged and export its page text for inspection."""
    from paperqa_pypdf import parse_pdf_to_pages

    pdf_path = Path(path).expanduser().resolve()
    parsed_text = parse_pdf_to_pages(pdf_path, **kwargs)
    _write_page_text_projection(pdf_path, parsed_text)
    return parsed_text
