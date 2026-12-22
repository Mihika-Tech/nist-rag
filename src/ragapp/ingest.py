import re
from dataclasses import dataclass
from pathlib import Path

import pymupdf


@dataclass(frozen=True)
class Page:
    doc_id: str
    page: int   # 1-indexed PDF page, NOT the number printed on the page
    text: str


def normalize(text: str) -> str:
    """Make text comparable: unify quote characters, collapse whitespace, lowercase."""
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u00ad", "")          # soft hyphens
    return re.sub(r"\s+", " ", text).strip().lower()


def load_pdf(path: Path) -> list[Page]:
    with pymupdf.open(path) as pdf:
        return [Page(path.stem, i + 1, p.get_text()) for i, p in enumerate(pdf)]


def load_corpus(raw_dir: Path) -> dict[str, list[Page]]:
    return {p.stem: load_pdf(p) for p in sorted(raw_dir.glob("*.pdf"))}