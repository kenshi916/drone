from typing import AsyncIterator
import asyncio, time, math
from .telemetry_client import Telemetry, Pose, Health
from .config import Config

async def mock_telemetry_loop(cfg: Config) -> AsyncIterator[Telemetry]:
    lat0, lon0 = 37.7749, -122.4194
    r = 0.001
    heading = 0.0
    battery = 100.0
    while True:
        t = time.time()
        angle = (t % 60) / 60.0 * 2 * math.pi
        lat = lat0 + r * math.cos(angle)
        lon = lon0 + r * math.sin(angle)
        heading = (heading + 5.0) % 360.0
        battery = max(0.0, battery - 0.02)

        yield Telemetry(
            id={"serial": cfg.serial},
            pose=Pose(lat=lat, lon=lon, alt_m=30.0, heading_deg=heading),
            health=Health(battery_pct=battery, gps_fix=True, sats=12, link_quality=1.0),
            ts_ms=int(t * 1000),
        )
        await asyncio.sleep(0.2)
