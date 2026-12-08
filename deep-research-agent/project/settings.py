"""Local settings; no secrets are written to the repository."""
import os
from dataclasses import dataclass
from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    fast_model: str
    llm_model: str
    tavily_key: str
    max_concurrency: int

    @classmethod
    def from_env(cls):
        load_dotenv()
        if not os.getenv("OPENAI_API_KEY") or not os.getenv("TAVILY_API_KEY"):
            raise ValueError("Set OPENAI_API_KEY and TAVILY_API_KEY in .env")
        return cls(
            fast_model=os.getenv("FAST_MODEL", "openai:gpt-4o-mini"),
            llm_model=os.getenv("LLM_MODEL", "openai:gpt-4o-mini"),
            tavily_key=os.environ["TAVILY_API_KEY"],
            max_concurrency=max(1, min(5, int(os.getenv("MAX_CONCURRENCY", "3")))),
        )
