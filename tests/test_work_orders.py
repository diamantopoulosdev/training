from fastapi.testclient import TestClient

from main import app
from services.work_orders_service import WorkOrderCreate, create_work_order

client = TestClient(app)


def test_create_work_order_service_returns_id_and_payload() -> None:
    payload = WorkOrderCreate(
        title="Replace filter",
        asset_id=12,
        priority=3,
        description="Quarterly PM",
    )
    result = create_work_order(payload)
    assert result.id
    assert result.title == payload.title
    assert result.asset_id == payload.asset_id
    assert result.priority == payload.priority
    assert result.description == payload.description


def test_create_work_order_endpoint_returns_id_and_payload() -> None:
    payload = {
        "title": "Fix conveyor",
        "asset_id": 101,
        "priority": 2,
        "description": "Motor noise",
    }
    response = client.post("/api/pms/work-orders", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["id"]
    assert data["title"] == payload["title"]
    assert data["asset_id"] == payload["asset_id"]
    assert data["priority"] == payload["priority"]
    assert data["description"] == payload["description"]


def test_create_work_order_endpoint_accepts_missing_description() -> None:
    payload = {
        "title": "Check compressor",
        "asset_id": 202,
        "priority": 4,
    }
    response = client.post("/api/pms/work-orders", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["description"] is None


def test_create_work_order_endpoint_allows_min_title_length() -> None:
    payload = {
        "title": "ABC",
        "asset_id": 303,
        "priority": 1,
    }
    response = client.post("/api/pms/work-orders", json=payload)
    assert response.status_code == 200


def test_create_work_order_missing_title_returns_422() -> None:
    payload = {
        "asset_id": 1,
        "priority": 2,
    }
    response = client.post("/api/pms/work-orders", json=payload)
    assert response.status_code == 422


def test_create_work_order_invalid_asset_type_returns_422() -> None:
    payload = {
        "title": "Bad asset type",
        "asset_id": "not-an-int",
        "priority": 2,
    }
    response = client.post("/api/pms/work-orders", json=payload)
    assert response.status_code == 422


def test_create_work_order_priority_out_of_range_returns_422() -> None:
    payload = {
        "title": "Bad priority",
        "asset_id": 10,
        "priority": 99,
    }
    response = client.post("/api/pms/work-orders", json=payload)
    assert response.status_code == 422


def test_create_work_order_negative_asset_id_returns_422() -> None:
    payload = {
        "title": "Negative asset id",
        "asset_id": -1,
        "priority": 2,
    }
    response = client.post("/api/pms/work-orders", json=payload)
    assert response.status_code == 422
