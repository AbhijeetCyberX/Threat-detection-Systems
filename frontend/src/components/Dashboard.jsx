import React from "react";

export default function Dashboard({ session, devices, logs, alerts }) {
  const redAlerts = alerts.filter((a) => a.red_alert);
  return (
    <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 12, marginBottom: 16 }}>
      <div style={{ padding: 14, background: "#1e293b", borderRadius: 6 }}>
        <div style={{ fontSize: 12, color: "#94a3b8" }}>Active Role & Scope</div>
        <div style={{ fontSize: 18, fontWeight: "bold" }}>{session.role.toUpperCase()}</div>
        <div style={{ fontSize: 12 }}>Scope: {session.active_device_scope || "ALL"}</div>
      </div>
      <div style={{ padding: 14, background: "#1e293b", borderRadius: 6 }}>
        <div style={{ fontSize: 12, color: "#94a3b8" }}>Visible Devices</div>
        <div style={{ fontSize: 22, fontWeight: "bold" }}>{devices.length}</div>
      </div>
      <div style={{ padding: 14, background: "#1e293b", borderRadius: 6 }}>
        <div style={{ fontSize: 12, color: "#94a3b8" }}>Normalized Logs</div>
        <div style={{ fontSize: 22, fontWeight: "bold" }}>{logs.length}</div>
      </div>
      <div style={{ padding: 14, background: redAlerts.length ? "#7f1d1d" : "#1e293b", borderRadius: 6 }}>
        <div style={{ fontSize: 12, color: "#fecaca" }}>RED ALERTS</div>
        <div style={{ fontSize: 22, fontWeight: "bold", color: "#fca5a5" }}>{redAlerts.length}</div>
      </div>
    </div>
  );
}