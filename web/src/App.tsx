import React, { useEffect, useRef, useState } from 'react'
import { connectTelemetry, Telemetry } from './api'
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'

type DroneState = Record<string, Telemetry>

export default function App() {
  const [drones, setDrones] = useState<DroneState>({})
  const wsRef = useRef<WebSocket | null>(null)

  useEffect(() => {
    wsRef.current = connectTelemetry((t) => {
      setDrones(prev => ({ ...prev, [t.id.serial]: t }))
    })
    return () => { wsRef.current?.close() }
  }, [])

  const first = Object.values(drones)[0]
  const center: [number, number] = first ? [first.pose.lat, first.pose.lon] : [37.7749, -122.4194]

  return (
    <div style={{ fontFamily: 'system-ui', padding: 16 }}>
      <h1>Atlas Dashboard (MVP)</h1>
      <p>Connected drones: {Object.keys(drones).length}</p>
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16 }}>
        <div style={{ border: '1px solid #ddd', borderRadius: 8, padding: 12 }}>
          <h2>Live Map</h2>
          <div style={{ height: 400 }}>
            <MapContainer center={center} zoom={15} style={{ height: '100%', width: '100%' }}>
              <TileLayer
                attribution='&copy; OpenStreetMap contributors'
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
              />
              {Object.values(drones).map(t => (
                <Marker position={[t.pose.lat, t.pose.lon]} key={t.id.serial}>
                  <Popup>
                    <b>{t.id.serial}</b><br/>
                    Alt: {t.pose.alt_m.toFixed(1)} m<br/>
                    Battery: {t.health.battery_pct.toFixed(1)}%
                  </Popup>
                </Marker>
              ))}
            </MapContainer>
          </div>
        </div>
        <div style={{ border: '1px solid #ddd', borderRadius: 8, padding: 12 }}>
          <h2>Live Telemetry</h2>
          <table width="100%" cellPadding={6}>
            <thead>
              <tr><th>Serial</th><th>Lat</th><th>Lon</th><th>Alt(m)</th><th>Head</th><th>Battery</th></tr>
            </thead>
            <tbody>
              {Object.values(drones).map(t => (
                <tr key={t.id.serial}>
                  <td>{t.id.serial}</td>
                  <td>{t.pose.lat.toFixed(6)}</td>
                  <td>{t.pose.lon.toFixed(6)}</td>
                  <td>{t.pose.alt_m.toFixed(1)}</td>
                  <td>{t.pose.heading_deg.toFixed(0)}°</td>
                  <td>{t.health.battery_pct.toFixed(1)}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
      <p style={{marginTop:16, color:'#666'}}>Streaming telemetry → map markers + table. Create missions via POST /missions and watch the companion log receipt.</p>
    </div>
  )
}
