import os
from typing import List, Optional
# pyrefly: ignore [missing-import]
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str = "VisionAttend AI Smart Classroom Attendance System"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "super_secret_visionattend_development_key_2026"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 43200  # 30 Days

    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./visionattend.db"

    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_URL: str = "redis://localhost:6379/0"

    # CORS
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
    ]

    # Directories
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    WEIGHTS_DIR: str = os.path.join(BASE_DIR, "data", "weights")
    EMBEDDINGS_DIR: str = os.path.join(BASE_DIR, "data", "embeddings")
    SNAPSHOTS_DIR: str = os.path.join(BASE_DIR, "data", "snapshots")

    # AI Model Settings
    FACE_MATCH_THRESHOLD: float = 0.60
    LIVENESS_THRESHOLD: float = 0.85
    YOLO_CONFIDENCE_THRESHOLD: float = 0.50

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()

# Ensure directories exist
os.makedirs(settings.WEIGHTS_DIR, exist_ok=True)
os.makedirs(settings.EMBEDDINGS_DIR, exist_ok=True)
os.makedirs(settings.SNAPSHOTS_DIR, exist_ok=True)
