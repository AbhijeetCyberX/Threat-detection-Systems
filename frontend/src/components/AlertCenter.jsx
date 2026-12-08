import React from "react";

export default function AlertCenter({ alerts, onInspectAlert }) {
  return (
    <div style={{ background: "#1e293b", padding: 12, borderRadius: 6, marginTop: 12 }}>
      <h3>Red Alerts & AI Assignment Queue (L1 / Security Engineer / Testing)</h3>
      {alerts.length === 0 && <div style={{ color: "#94a3b8" }}>No alerts triggered yet.</div>}
      {alerts.map((a) => (
        <div
          key={a.alert_id}
          style={{
            padding: 10,
            marginBottom: 8,
            borderRadius: 4,
            background: "#450a0a",
            border: "1px solid #f87171",
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <strong>RED ALERT • {a.alert_id} • {a.threat_category}</strong>
            <button onClick={() => onInspectAlert(a)} style={{ cursor: "pointer" }}>
              Inspect Rust Trace & Why
            </button>
          </div>
          <div style={{ fontSize: 13, marginTop: 4 }}>{a.ai_summary}</div>
          <div style={{ fontSize: 12, color: "#fecaca", marginTop: 4 }}>
            Assigned To: <strong>{a.assigned_to_role}</strong> | Queue: <strong>{a.assigned_queue}</strong> | Testing: <strong>{a.testing_mode}</strong>
          </div>
        </div>
      ))}
    </div>
  );
}