import React from "react";

export default function DeviceList({ devices, selectedDevice, onSelectDevice }) {
  return (
    <div style={{ background: "#1e293b", padding: 12, borderRadius: 6 }}>
      <h3>Endpoints (IP Drill-Down)</h3>
      <button onClick={() => onSelectDevice("")} style={{ marginBottom: 8 }}>
        All Devices
      </button>
      <div style={{ maxHeight: 340, overflowY: "auto" }}>
        {devices.map((d) => (
          <div
            key={d.device_id}
            onClick={() => onSelectDevice(d.device_id)}
            style={{
              padding: 8,
              marginBottom: 6,
              borderRadius: 4,
              cursor: "pointer",
              background: selectedDevice === d.device_id ? "#334155" : "#0f172a",
              borderLeft: `4px solid ${d.status === "ALERT" ? "#ef4444" : "#22c55e"}`,
            }}
          >
            <strong>{d.device_id}</strong> — {d.ip_address}
            <div style={{ fontSize: 12, color: "#94a3b8" }}>{d.hostname} ({d.os_type})</div>
          </div>
        ))}
      </div>
    </div>
  );
}