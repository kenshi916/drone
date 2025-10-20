# Sends mock telemetry into the backend over WebSocket (no drone required).
import asyncio, json, math, time, websockets

BACKEND_WS = "ws://localhost:8000/ws/telemetry"
SERIAL = "DRONE-MOCK-001"

async def main():
    async with websockets.connect(BACKEND_WS, max_size=2**20) as ws:
        t0 = time.time()
        while True:
            t = time.time()
            angle = (t - t0) / 10.0
            lat = 37.7749 + 0.001 * math.cos(angle)
            lon = -122.4194 + 0.001 * math.sin(angle)
            msg = {
                "id": {"serial": SERIAL},
                "pose": {"lat": lat, "lon": lon, "alt_m": 30.0, "heading_deg": (angle*57.3)%360},
                "health": {"battery_pct": max(0.0, 100.0 - (t - t0) * 0.05), "gps_fix": True, "sats": 12, "link_quality": 1.0},
                "ts_ms": int(t*1000)
            }
            await ws.send(json.dumps(msg))
            await asyncio.sleep(0.2)

if __name__ == "__main__":
    asyncio.run(main())
