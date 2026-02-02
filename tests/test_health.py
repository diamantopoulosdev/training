from fastapi.testclient import TestClient

from core.config import settings
from main import app

client = TestClient(app)


def test_health_endpoint_status_ok() -> None:
    response = client.get("/api/pms/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_health_endpoint_includes_config_values() -> None:
    response = client.get("/api/pms/health")
    data = response.json()
    assert data["app_name"] == settings.app_name
    assert data["environment"] == settings.environment
    assert data["version"] == settings.app_version
