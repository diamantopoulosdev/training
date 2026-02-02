from core.config import settings


def get_health() -> dict:
    return {
        "status": "ok",
        "app_name": settings.app_name,
        "environment": settings.environment,
        "version": settings.app_version,
    }