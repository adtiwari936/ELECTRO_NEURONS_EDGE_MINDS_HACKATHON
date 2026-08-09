from dataclasses import dataclass
from pathlib import Path
import os


@dataclass
class Config:
    documents_dir: Path = Path(os.getenv("DOCUMENTS_DIR", "Documents"))
    output_dir: Path = Path(os.getenv("OUTPUT_DIR", "output"))
    top_k: int = int(os.getenv("TOP_K", "5"))
    max_subquestions: int = int(os.getenv("MAX_SUBQUESTIONS", "4"))
    chunk_size: int = int(os.getenv("CHUNK_SIZE", "1200"))
    overlap: int = int(os.getenv("CHUNK_OVERLAP", "250"))
    snippet_chars: int = int(os.getenv("SNIPPET_CHARS", "1000"))