from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):

    # Ollama
    OLLAMA_MODEL: str
    TEMPERATURE: float
    MEMORY_WINDOW: int

    # OpenAI Evaluation
    OPENAI_API_KEY: str
    OPENAI_EVAL_MODEL: str

    # Paths
    SYSTEM_PROMPT_PATH: str
    KNOWLEDGE_PATH: str
    DATASET_PATH: str
    REPORT_PATH: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()