export type Telemetry = {
  id: { serial: string };
  pose: { lat: number; lon: number; alt_m: number; heading_deg: number };
  health: { battery_pct: number; gps_fix: boolean; sats: number; link_quality: number };
  ts_ms: number;
};

export function connectTelemetry(onMsg: (t: Telemetry)=>void) {
  const ws = new WebSocket("ws://localhost:8000/ws/telemetry");
  ws.onmessage = (ev) => {
    try {
      const msg = JSON.parse(ev.data);
      if (msg.type === "TELEMETRY") {
        onMsg(msg.payload as Telemetry);
      }
    } catch {}
  };
  return ws;
}
