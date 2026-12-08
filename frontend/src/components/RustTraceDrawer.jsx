import React from "react";

export default function RustTraceDrawer({ alert, onClose }) {
  if (!alert) return null;
  return (
    <div style={{ position: "fixed", right: 0, top: 0, bottom: 0, width: 420, background: "#020617", color: "#f8fafc", padding: 18, borderLeft: "2px solid #ef4444", overflowY: "auto", zIndex: 50 }}>
      <button onClick={onClose} style={{ float: "right", cursor: "pointer" }}>Close</button>
      <h3>Rust Detection Trace</h3>
      <p style={{ fontSize: 13, color: "#fca5a5" }}><strong>Why Triggered:</strong> {alert.rust_why_triggered}</p>
      <p style={{ fontSize: 12, color: "#94a3b8" }}><strong>MITRE Tactic:</strong> {alert.mitre_tactic}</p>
      <h4>Execution Steps</h4>
      {(alert.rust_trace || []).map((t, idx) => (
        <div key={idx} style={{ padding: 8, marginBottom: 6, background: "#0f172a", borderRadius: 4, fontSize: 12 }}>
          <strong>{t.step}</strong> — {t.matched ? "MATCHED" : "clear"}
          <div>{t.detail}</div>
        </div>
      ))}
    </div>
  );
}