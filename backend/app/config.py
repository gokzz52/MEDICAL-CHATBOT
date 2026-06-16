from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Medical AI Chatbot"
    api_prefix: str = "/api"
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    database_url: str = "sqlite:///./medical_chatbot.db"
    jwt_secret: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 30
    refresh_token_days: int = 7
    data_dir: Path = Path("../data")
    vectorstore_dir: Path = Path("../vectorstore")
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    reranker_model: str = "BAAI/bge-reranker-large"
    llm_model: str = "meta-llama/Meta-Llama-3-8B-Instruct"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    retrieval_k: int = 10
    rerank_top_n: int = 5

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()

