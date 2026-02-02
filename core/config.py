import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "training-api")
    environment: str = os.getenv("ENVIRONMENT", "local")
    app_version: str = os.getenv("APP_VERSION", "0.1.0")


settings = Settings()