import os
from dataclasses import dataclass


def _get_float_env(name: str, default: float) -> float:
    raw = os.getenv(name)
    if raw is None or raw == "":
        return default
    try:
        return float(raw)
    except ValueError:
        return default


@dataclass(frozen=True)
class Settings:
    app_name: str
    app_version: str
    environment: str
    log_level: str
    readiness_delay_seconds: float

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            app_name=os.getenv("APP_NAME", "gitops-demo-api"),
            app_version=os.getenv("APP_VERSION", "0.1.0-local"),
            environment=os.getenv("APP_ENVIRONMENT", "local"),
            log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
            readiness_delay_seconds=_get_float_env("READINESS_DELAY_SECONDS", 0.0),
        )
    
settings = Settings.from_env()