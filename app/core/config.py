from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    openai_api_key: str
    openai_chat_model: str
    openai_embedding_model: str = "text-embedding-3-small"

    qdrant_url: str = "http://localhost:6333"
    qdrant_api_key: str | None = None
    qdrant_collection: str = "engineering_documents"

    chunk_size_tokens: int = Field(default=500)
    chunk_overlap_tokens: int = Field(default=75)
    top_k: int = Field(default=5)


@lru_cache
def get_settings() -> Settings:
    return Settings()