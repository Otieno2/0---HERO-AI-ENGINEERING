from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="HERO_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_environment: Literal["development", "test", "production"] = "development"
    ollama_url: str = "http://127.0.0.1:11434"
    chat_model: str = "gemma3:1b"
    embed_model: str = "embeddinggemma"
    chroma_path: Path = Path("data/chroma")
    history_path: Path = Path("data/history.jsonl")
    top_k: int = Field(default=5, ge=1, le=20)
    max_upload_bytes: int = Field(default=10_000_000, ge=1_024, le=50_000_000)
