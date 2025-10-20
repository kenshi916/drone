import asyncio, json, websockets
from pydantic import BaseModel
from .config import Config

class Pose(BaseModel):
    lat: float
    lon: float
    alt_m: float
    heading_deg: float

class Health(BaseModel):
    battery_pct: float
    gps_fix: bool
    sats: int
    link_quality: float

class Telemetry(BaseModel):
    id: dict
    pose: Pose
    health: Health
    ts_ms: int

async def send_telemetry_and_listen(cfg: Config, telemetry_iter):
    async with websockets.connect(cfg.backend_ws, max_size=2**20) as ws:
        async def send_loop():
            async for t in telemetry_iter:
                await ws.send(t.model_dump_json())

        async def recv_loop():
            while True:
                msg = await ws.recv()
                try:
                    data = json.loads(msg)
                    if data.get("type") == "MISSION":
                        # Placeholder: log the mission; real code would engage MAVSDK
                        mission = data.get("payload", {})
                        print(f"[COMPANION {cfg.serial}] Received mission:", mission)
                except Exception:
                    pass

        await asyncio.gather(send_loop(), recv_loop())
