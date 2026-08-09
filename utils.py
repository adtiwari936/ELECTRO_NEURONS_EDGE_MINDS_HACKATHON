import re
from pathlib import Path
from typing import List


def read_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def chunk_text(text: str, chunk_size: int = 600, overlap: int = 100) -> List[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []

    chunks = []
    step = max(1, chunk_size - overlap)
    i = 0

    while i < len(text):
        chunks.append(text[i:i + chunk_size])
        i += step

    return chunks


def keyword_score(query: str, text: str) -> int:
    query_words = [
        w.lower() for w in re.findall(r"[a-zA-Z0-9]+", query)
        if len(w) > 2
    ]
    text_lower = text.lower()
    return sum(text_lower.count(word) for word in query_words)


def ensure_dir(path: Path):
    path.mkdir(parents=True, exist_ok=True)