from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .schema import Telemetry
from .telemetry_manager import manager, persist_telemetry
from .router_missions import router as missions
from .router_devices import router as devices
from .router_events import router as events
from .db import get_db
from .models import TelemetryRow
from .init_db import init_db
import json

app = FastAPI(title="Atlas Backend MVP")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(missions)
app.include_router(devices)
app.include_router(events)

@app.on_event("startup")
def _startup():
    init_db()

@app.websocket("/ws/telemetry")
async def telemetry_ws(ws: WebSocket, db: Session = Depends(get_db)):
    await ws.accept()
    manager.register_ws(ws)
    try:
        while True:
            msg = await ws.receive_text()
            try:
                t = Telemetry.model_validate_json(msg)
                manager.upsert(t)
                persist_telemetry(t, db)
                await manager.broadcast(json.dumps({"type": "TELEMETRY", "payload": t.model_dump()}))
            except Exception:
                pass
    except WebSocketDisconnect:
        manager.unregister_ws(ws)

@app.get("/telemetry/recent")
def telemetry_recent(limit: int = Query(100, le=1000), db: Session = Depends(get_db)):
    rows = db.query(TelemetryRow).order_by(TelemetryRow.ts_ms.desc()).limit(limit).all()
    return [{
        "serial": r.serial,
        "pose": {"lat": r.lat, "lon": r.lon, "alt_m": r.alt_m, "heading_deg": r.heading_deg},
        "health": {"battery_pct": r.battery_pct, "gps_fix": r.gps_fix, "sats": r.sats, "link_quality": r.link_quality},
        "ts_ms": r.ts_ms
    } for r in rows]
