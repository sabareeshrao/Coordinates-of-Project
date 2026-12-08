"""Environment and model identity configuration."""
from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv


@dataclass(frozen=True)
class Config:
    data: Path
    indexes: Path
    qdrant: str
    embed: str
    rerank: str
    answer_model: str
    size: int
    threshold: float | None

    @classmethod
    def load(cls):
        load_dotenv()
        raw = os.getenv("RERANK_THRESHOLD", "").strip()
        size = int(os.getenv("CHUNK_SIZE", "512"))
        if size not in (256, 512, 1024):
            raise ValueError("CHUNK_SIZE must be 256, 512 or 1024")
        return cls(Path(os.getenv("DATA_DIR", "data")), Path(os.getenv("INDEX_DIR", "indexes")),
                   os.getenv("QDRANT_URL", "http://localhost:6333"),
                   os.getenv("EMBED_MODEL", "BAAI/bge-small-en-v1.5"),
                   os.getenv("RERANK_MODEL", "cross-encoder/ms-marco-MiniLM-L-6-v2"),
                   os.getenv("ANSWER_MODEL", "gpt-4o-mini"), size, float(raw) if raw else None)
