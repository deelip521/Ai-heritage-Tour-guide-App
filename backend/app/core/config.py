"""Application configuration using Pydantic Settings."""

from functools import lru_cache
from pathlib import Path
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]
ROOT_ENV = BASE_DIR.parent / ".env"
BACKEND_ENV = BASE_DIR / ".env"


class Settings(BaseSettings):
    APP_NAME: str = "Heritage Guide"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "heritage-guide-dev-secret-key-change-in-production-2026"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    DATABASE_URL: str = f"sqlite:///{(BASE_DIR / 'data' / 'heritage_guide.db').as_posix()}"
    CORS_ORIGINS: str = "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173"

    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.5-flash"
    GEMINI_EMBEDDING_MODEL: str = "text-embedding-004"

    AI_RATE_LIMIT_PER_MINUTE: int = 30

    ADMIN_EMAIL: str = "admin@heritageguide.in"
    ADMIN_PASSWORD: str = "Admin@Heritage123"

    model_config = SettingsConfigDict(
        env_file=[str(ROOT_ENV), str(BACKEND_ENV)],
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]

    @property
    def gemini_configured(self) -> bool:
        key = (self.GEMINI_API_KEY or "").strip()
        return bool(key) and not key.startswith("your-") and key != "demo"


@lru_cache
def get_settings() -> Settings:
    return Settings()
