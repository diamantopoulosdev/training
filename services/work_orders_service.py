from typing import Optional
from uuid import uuid4

from pydantic import BaseModel, Field


def _model_dump(model: BaseModel) -> dict:
    if hasattr(model, "model_dump"):
        return model.model_dump()
    return model.dict()


class WorkOrderCreate(BaseModel):
    title: str = Field(..., min_length=3)
    asset_id: int = Field(..., gt=0)
    priority: int = Field(..., ge=1, le=5)
    description: Optional[str] = Field(None, max_length=500)


class WorkOrderResponse(WorkOrderCreate):
    id: str


def create_work_order(payload: WorkOrderCreate) -> WorkOrderResponse:
    return WorkOrderResponse(id=str(uuid4()), **_model_dump(payload))