from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict

from utils import read_text_file, chunk_text, keyword_score


@dataclass
class Evidence:
    file: str
    score: int
    snippet: str


def load_documents(folder: Path) -> Dict[str, str]:
    docs = {}

    if not folder.exists() or not folder.is_dir():
        return docs

    for path in folder.rglob("*.txt"):
        if path.is_file():
            try:
                docs[str(path)] = read_text_file(path)
            except Exception:
                pass

    return docs


def local_search(
    query: str,
    docs: Dict[str, str],
    top_k: int = 3,
    chunk_size: int = 600,
    overlap: int = 100,
    snippet_chars: int = 400
) -> List[Evidence]:
    results = []

    for file, content in docs.items():
        chunks = chunk_text(content, chunk_size=chunk_size, overlap=overlap)

        for chunk in chunks:
            score = keyword_score(query, chunk)
            if score > 0:
                results.append(
                    Evidence(
                        file=file,
                        score=score,
                        snippet=chunk[:snippet_chars].strip()
                    )
                )

    results.sort(key=lambda x: x.score, reverse=True)
    return results[:top_k]