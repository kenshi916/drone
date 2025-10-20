from fastapi import APIRouter
from .telemetry_manager import manager

router = APIRouter(prefix="/devices", tags=["devices"])

@router.get("/telemetry")
def list_latest():
    return {k: v.model_dump() for k, v in manager.latest_all().items()}
