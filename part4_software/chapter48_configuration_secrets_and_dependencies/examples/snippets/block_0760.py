from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="HERO_",
        env_file=".env",
        env_file_encoding="utf-8",
    )

    chunk_chars: int = Field(default=900, ge=100, le=10_000)
    chunk_overlap: int = Field(default=120, ge=0, le=9_999)

    @model_validator(mode="after")
    def validate_chunk_settings(self):
        if self.chunk_overlap >= self.chunk_chars:
            raise ValueError("chunk_overlap must be smaller than chunk_chars")
        return self
