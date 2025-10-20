from fastapi import APIRouter
from .schema import Event
from .telemetry_manager import manager

router = APIRouter(prefix="/events", tags=["events"])

@router.post("")
def create_event(e: Event):
    manager.add_event(e)
    return {"ok": True}

@router.get("")
def list_events():
    return [e.model_dump() for e in manager.get_events()]
