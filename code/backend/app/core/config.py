import os
from dataclasses import dataclass
from pathlib import Path


def _env_bool(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    app_name: str = "QualityForge AI API"
    env: str = os.getenv("QF_ENV", "development")
    api_prefix: str = "/api/v1"
    database_url: str = os.getenv(
        "QF_DATABASE_URL",
        "postgresql+psycopg://qualityforge:qualityforge@localhost:5432/qualityforge",
    )
    redis_url: str = os.getenv("QF_REDIS_URL", "redis://localhost:6379/0")
    jwt_secret: str = os.getenv("QF_JWT_SECRET", "change-me")
    access_token_minutes: int = int(os.getenv("QF_ACCESS_TOKEN_MINUTES", "15"))
    refresh_token_days: int = int(os.getenv("QF_REFRESH_TOKEN_DAYS", "7"))
    file_size_limit_mb: int = int(os.getenv("QF_FILE_SIZE_LIMIT_MB", "250"))
    default_run_timeout_seconds: int = int(os.getenv("QF_DEFAULT_RUN_TIMEOUT_SECONDS", "1200"))
    max_run_timeout_seconds: int = int(os.getenv("QF_MAX_RUN_TIMEOUT_SECONDS", "3600"))
    inline_execution: bool = _env_bool("QF_INLINE_EXECUTION", True)
    default_executor_backend: str = os.getenv("QF_EXECUTOR_BACKEND", "local_simulator")
    auto_create_schema: bool = _env_bool("QF_AUTO_CREATE_SCHEMA", False)

    @property
    def backend_root(self) -> Path:
        return Path(__file__).resolve().parents[2]

    @property
    def local_storage_root(self) -> Path:
        configured = os.getenv("QF_LOCAL_STORAGE_ROOT")
        if configured:
            return Path(configured).resolve()
        return self.backend_root / "var"


settings = Settings()

for subdir in ("uploads", "quarantine", "artifacts", "runs"):
    (settings.local_storage_root / subdir).mkdir(parents=True, exist_ok=True)
