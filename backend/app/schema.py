from pydantic import BaseModel, Field
from typing import List
import time

class DroneId(BaseModel):
    serial: str

class Pose(BaseModel):
    lat: float
    lon: float
    alt_m: float
    heading_deg: float

class Health(BaseModel):
    battery_pct: float = 100.0
    gps_fix: bool = True
    sats: int = 10
    link_quality: float = 1.0

class Telemetry(BaseModel):
    id: DroneId
    pose: Pose
    health: Health
    ts_ms: int = Field(default_factory=lambda: int(time.time() * 1000))

class Waypoint(BaseModel):
    lat: float
    lon: float
    alt_m: float
    hold_s: float = 0.0

class Mission(BaseModel):
    mission_id: str
    waypoints: List[Waypoint]
    policy: str = "RTL_ON_LOW_BATT"

class Event(BaseModel):
    type: str
    severity: str
    message: str
    ts_ms: int
    id: DroneId
