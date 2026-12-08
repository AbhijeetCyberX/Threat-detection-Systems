import React, { useState } from "react";

export default function LogExplorer({ logs, onFilterSource }) {
  const [sourceFilter, setSourceFilter] = useState("");
  const [ipQuery, setIpQuery] = useState("");

  function applySource(val) {
    setSourceFilter(val);
    onFilterSource(val);
  }

  const filtered = logs.filter((l) =>
    ipQuery ? l.source_ip.includes(ipQuery) || l.raw_payload.toLowerCase().includes(ipQuery.toLowerCase()) : true
  );

  return (
    <div style={{ background: "#1e293b", padding: 12, borderRadius: 6 }}>
      <h3>Unified Log Stream (Firewall / App / Email)</h3>
      <div style={{ display: "flex", gap: 8, marginBottom: 10 }}>
        <select value={sourceFilter} onChange={(e) => applySource(e.target.value)}>
          <option value="">All Sources</option>
          <option value="firewall">Firewall</option>
          <option value="app">Application</option>
          <option value="email">Email / Phishing</option>
          <option value="syslog">Syslog</option>
        </select>
        <input
          placeholder="Filter by IP or keyword..."
          value={ipQuery}
          onChange={(e) => setIpQuery(e.target.value)}
          style={{ flex: 1, padding: 6 }}
        />
      </div>
      <div style={{ maxHeight: 280, overflowY: "auto", fontSize: 12 }}>
        {filtered.map((l) => (
          <div
            key={l.log_id}
            style={{
              padding: 8,
              marginBottom: 6,
              background: l.red_alert ? "#450a0a" : "#0f172a",
              border: l.red_alert ? "1px solid #ef4444" : "1px solid #334155",
              borderRadius: 4,
            }}
          >
            <strong>[{l.severity}]</strong> {l.device_id} ({l.source_ip}) • <em>{l.log_source}</em>
            <div>{l.raw_payload}</div>
          </div>
        ))}
      </div>
    </div>
  );
}