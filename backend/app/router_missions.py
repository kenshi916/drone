from fastapi import APIRouter
from .schema import Mission
from .telemetry_manager import manager
import json

router = APIRouter(prefix="/missions", tags=["missions"])

@router.post("")
async def create_mission(m: Mission):
    manager.put_mission(m)
    await manager.broadcast(json.dumps({"type": "MISSION", "payload": m.model_dump()}))
    return {"ok": True, "mission_id": m.mission_id}
