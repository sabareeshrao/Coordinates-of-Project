"""Validated runtime configuration and strict local policy."""
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit
import os
from dotenv import load_dotenv

TOP_K = 6
MIN_RELEVANT = 2
MAX_RETRIEVAL_REWRITES = 1
MAX_ANSWER_REWRITES = 1
MAX_REGENERATIONS = 2
MAX_WEB_SEARCHES = 1
MAX_MODEL_CALLS = 30
RECURSION_LIMIT = 50


def local_endpoint(value):
    p = urlsplit(value)
    if p.scheme != "http" or p.hostname not in ("127.0.0.1", "localhost", "::1") or p.username or p.password or p.query or p.fragment or p.path not in ("", "/"):
        raise ValueError("Ollama must use a loopback HTTP endpoint")
    # Avoid a DNS lookup for localhost; use the literal loopback address.
    host = "[::1]" if p.hostname == "::1" else "127.0.0.1"
    return f"http://{host}:{p.port or 11434}"


@dataclass(frozen=True)
class Config:
    backend: str = "local"
    allow_web: bool = False
    local_model: str = "llama3.1:8b"
    embed_model: str = "nomic-embed-text"
    ollama_url: str = "http://127.0.0.1:11434"
    api_model: str = "gpt-4o-mini"
    data: Path = Path("data")
    indexes: Path = Path("indexes")
    chunk_size: int = 512

    def __post_init__(self):
        if self.backend not in ("local", "api"):
            raise ValueError("Backend must be local or api")
        object.__setattr__(self, "ollama_url", local_endpoint(self.ollama_url))
        if self.local_model not in ("llama3.1:8b", "llama3.1:latest") or self.embed_model not in ("nomic-embed-text", "nomic-embed-text:latest"):
            raise ValueError("Only explicitly supported downloaded local models are allowed")
        if self.chunk_size not in (256,512,1024):
            raise ValueError("Unsupported chunk size")

    @property
    def private(self):
        return self.backend == "local" and not self.allow_web

    @classmethod
    def load(cls):
        load_dotenv()
        web = os.getenv("ALLOW_WEB", "false").lower()
        if web not in ("true", "false"):
            raise ValueError("ALLOW_WEB must be true or false")
        return cls(backend=os.getenv("MODEL_BACKEND","local"), allow_web=web=="true",
                   local_model=os.getenv("LOCAL_MODEL","llama3.1:8b"), embed_model=os.getenv("EMBED_MODEL","nomic-embed-text"),
                   ollama_url=os.getenv("OLLAMA_BASE_URL","http://127.0.0.1:11434"), api_model=os.getenv("API_MODEL","gpt-4o-mini"),
                   data=Path(os.getenv("DATA_DIR","data")), indexes=Path(os.getenv("INDEX_DIR","indexes")),
                   chunk_size=int(os.getenv("CHUNK_SIZE","512")))
