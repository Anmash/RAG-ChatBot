from pathlib import Path # Handles filesystem paths
from pydantic_settings import BaseSettings, SettingsConfigDict # pydantic-settings is a Python library used to load, validate, 
# and manage application configuration from environment variables, .env files and other sources. If OLLAMA_MODEL is missing, 
# Pydantic raises a validation error because it is required.

BASE_DIR = Path(__file__).resolve().parents[2] # path of the current settings.py file. Moves up three directory levels

class Settings(BaseSettings):

    APP_NAME: str = "RAG Chatbot"
    APP_ENV: str = "development"
    DEBUG: bool = True

    OPENAI_MODEL: str = "gpt-5-mini"
    TEMPERATURE: float = 0.0

    EMBEDDING_MODEL: str = "text-embedding-3-small"

    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 75

    RETRIEVAL_TOP_K: int = 2
    MMR_TOP_K: int = 2
    MMR_LAMBDA: float = 0.5

    RERANKING_ENABLED: bool = True
    RERANKING_TOP_K: int = 2

    CACHE_ENABLED: bool = True
    CACHE_TTL_SECONDS: int = 3600

    MEMORY_WINDOW: int = 3
    MEMORY_SUMMARY_ENABLED: bool = True

    SYSTEM_PROMPT_PATH: str = "app/prompts/system_prompt.txt"
    KNOWLEDGE_PATH: str = "knowledge/"
    DATASET_PATH: str = "datasets/golden_dataset.jsonl"
    REPORT_PATH: str = "reports"

    OPENAI_API_KEY: str | None = None
    OPENAI_EVAL_MODEL: str = "gpt-5-mini"

    LANGSMITH_TRACING: bool = True
    LANGSMITH_PROJECT: str = "rag-chatbot"
    LANGSMITH_ENDPOINT: str = "https://api.smith.langchain.com"
    LANGSMITH_API_KEY: str | None = None

    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env",env_file_encoding="utf-8",
        extra="ignore",case_sensitive=True,)

settings = Settings()

import os
os.environ["LANGSMITH_TRACING"] = str(settings.LANGSMITH_TRACING).lower()
os.environ["LANGSMITH_PROJECT"] = settings.LANGSMITH_PROJECT
os.environ["LANGSMITH_ENDPOINT"] = settings.LANGSMITH_ENDPOINT

if settings.LANGSMITH_API_KEY:
    os.environ["LANGSMITH_API_KEY"] = settings.LANGSMITH_API_KEY