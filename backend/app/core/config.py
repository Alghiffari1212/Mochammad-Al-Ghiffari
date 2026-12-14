from functools import lru_cache
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Konfigurasi terpusat berbasis environment variable (tanpa hardcode secret)."""

    APP_NAME: str = "Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI"
    APP_VERSION: str = "1.0.0"
    APP_ENV: str = "development"
    DEBUG: bool = False

    DATABASE_URL: str = "sqlite:///./earsip_desa.db"

    SECRET_KEY: str = "CHANGE_ME_IN_ENV_FILE_32_CHARS_MINIMUM"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    MODEL_PATH: str = "./artifacts/knn_k14_model.pkl"
    SCALER_PATH: str = "./artifacts/tfidf_vectorizer.pkl"
    KNN_NEIGHBORS: int = 14
    AI_TIMEOUT_MS: int = 5000

    MAX_FILE_SIZE_MB: int = 5
    ALLOWED_MIME_TYPES: str = "application/pdf,image/jpeg,image/png"
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:5173"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def allowed_mime_list(self) -> List[str]:
        return [m.strip() for m in self.ALLOWED_MIME_TYPES.split(",") if m.strip()]

    @property
    def max_file_size_bytes(self) -> int:
        return self.MAX_FILE_SIZE_MB * 1024 * 1024

    @property
    def cors_origin_list(self) -> List[str]:
        return [o.strip() for o in self.CORS_ORIGINS.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
