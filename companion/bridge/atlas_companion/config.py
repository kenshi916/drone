from dataclasses import dataclass

@dataclass
class Config:
    backend_ws: str = "ws://localhost:8000/ws/telemetry"
    serial: str = "DRONE-001"
