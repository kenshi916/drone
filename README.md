# Atlas Drone Systems — MVP Scaffold

This repo is a **starter scaffold** for your AI-driven drone fleet platform. It’s designed to get you coding *immediately* with a clean architecture:

```
atlas-drone-systems/
├─ common/
│  └─ protos/atlas.proto           # Protobuf for Telemetry, Mission, Events
├─ backend/
│  ├─ app/main.py                  # FastAPI backend + WebSocket for telemetry
│  ├─ app/schema.py                # Pydantic models mirroring protobuf
│  ├─ app/router_missions.py       # Mission CRUD + publish
│  ├─ app/router_devices.py        # Device registration
│  ├─ app/router_events.py         # Events ingest
│  ├─ app/telemetry_manager.py     # In-memory telemetry hub (replace with DB)
│  ├─ requirements.txt
│  ├─ Dockerfile
│  └─ uvicorn_dev.sh
├─ companion/
│  ├─ bridge/requirements.txt
│  ├─ bridge/atlas_companion/
│  │  ├─ __init__.py
│  │  ├─ config.py
│  │  ├─ mavsdk_bridge.py          # (skeleton) setpoints & telemetry via MAVSDK
│  │  ├─ telemetry_client.py       # WebSocket client → backend
│  │  ├─ failsafe_manager.py       # battery/GPS/link checks
│  │  └─ main.py                   # entrypoint wiring it all together
│  └─ Dockerfile
├─ web/
│  ├─ package.json
│  ├─ index.html
│  ├─ src/main.tsx
│  ├─ src/App.tsx
│  ├─ src/api.ts                   # calls backend, websocket handling
│  ├─ tsconfig.json
│  └─ vite.config.ts
├─ docker-compose.yml
└─ scripts/
   └─ mock_drone_feed.py           # Mock telemetry generator for local dev
```

> **Note:** This scaffold avoids heavy deps (PX4/ROS 2) so you can run it locally in minutes. Swap the mock with real MAVSDK/ROS 2 when you connect hardware.

## Quickstart

### 0) Prereqs
- Python 3.10+
- Node 18+
- (Optional) Docker

### 1) Start backend
```
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r app/requirements.txt
./uvicorn_dev.sh
```

### 2) Start mock telemetry (in a new terminal)
```
cd scripts
python mock_drone_feed.py
```

### 3) Start web dashboard
```
cd web
npm install
npm run dev
```

Open http://localhost:5173 — see live telemetry stream on the map placeholder.

## Next steps
- Replace mock with **companion/bridge** on a Jetson; point `telemetry_client.py` to backend WebSocket.
- Replace in-memory telemetry with Postgres/TimescaleDB.
- Add **TLS**, device identity, and JWT auth.
- Add **Mission Executor**: backend publishes missions; companion receives & executes via MAVSDK.
- Add OTA + signed images in production.

## Safety
This repo is for software scaffolding only. It contains **no flight-critical** control logic. Always follow local laws and safety practices when operating drones.


---

## Database (Postgres) — optional but recommended
You can run everything with Docker now:

```
docker compose up --build
```

- Backend: http://localhost:8000
- Web: http://localhost:5173
- Postgres: localhost:5432 (atlas/atlas)

The backend persists telemetry to Postgres and exposes `GET /telemetry/recent`.
The companion mock now **receives missions** broadcast from the backend (see its console logs).

### Create a mission
```
curl -X POST http://localhost:8000/missions -H "Content-Type: application/json" -d '{
  "mission_id": "demo-1",
  "waypoints": [
    {"lat": 37.775, "lon": -122.418, "alt_m": 35, "hold_s": 2},
    {"lat": 37.776, "lon": -122.420, "alt_m": 35, "hold_s": 2}
  ],
  "policy": "RTL_ON_LOW_BATT"
}'
```
Watch the **companion** container print: `Received mission: ...`

### Note
For production, add TLS, mTLS device identity, and replace the mock loop with a real MAVSDK telemetry loop.
