from fastapi import APIRouter

from services.health_service import get_health
from services.work_orders_service import (
    WorkOrderCreate,
    WorkOrderResponse,
    create_work_order,
)

router = APIRouter(prefix="/api/pms", tags=["pms"])


@router.get("/health")
def health() -> dict:
    return get_health()


@router.post("/work-orders", response_model=WorkOrderResponse)
def create_work_order_endpoint(payload: WorkOrderCreate) -> WorkOrderResponse:
    return create_work_order(payload)