from typing import Dict, List
from .schema import Telemetry, Event, Mission
from .db import get_db
from .models import TelemetryRow
from contextlib import contextmanager

class TelemetryManager:
    def __init__(self) -> None:
        self._latest: Dict[str, Telemetry] = {}
        self._events: List[Event] = []
        self._missions: Dict[str, Mission] = {}
        self._ws_clients = set()

    # Telemetry
    def upsert(self, t: Telemetry) -> None:
        self._latest[t.id.serial] = t

    def latest_all(self) -> Dict[str, Telemetry]:
        return self._latest

    # Events
    def add_event(self, e: Event) -> None:
        self._events.append(e)

    def get_events(self) -> List[Event]:
        return list(self._events)

    # Missions
    def put_mission(self, m: Mission) -> None:
        self._missions[m.mission_id] = m

    def get_mission(self, mission_id: str) -> Mission:
        return self._missions[mission_id]

    # WS client tracking
    def register_ws(self, ws):
        self._ws_clients.add(ws)

    def unregister_ws(self, ws):
        self._ws_clients.discard(ws)

    async def broadcast(self, message: str):
        dead = []
        for ws in list(self._ws_clients):
            try:
                await ws.send_text(message)
            except Exception:
                dead.append(ws)
        for ws in dead:
            self.unregister_ws(ws)

manager = TelemetryManager()

def persist_telemetry(t: Telemetry, db):
    row = TelemetryRow(
        serial=t.id.serial,
        lat=t.pose.lat, lon=t.pose.lon, alt_m=t.pose.alt_m,
        heading_deg=t.pose.heading_deg,
        battery_pct=t.health.battery_pct,
        gps_fix=t.health.gps_fix,
        sats=t.health.sats,
        link_quality=t.health.link_quality,
        ts_ms=t.ts_ms,
    )
    db.add(row)
    db.commit()
