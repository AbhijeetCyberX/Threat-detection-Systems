import React, { useState } from "react";

export default function WebTerminal({ apiBase }) {
  const [cmd, setCmd] = useState("status");
  const [history, setHistory] = useState(["$ status -> SentinelCore Engine: ONLINE"]);

  async function runCmd(e) {
    e.preventDefault();
    const res = await fetch(`${apiBase}/terminal/exec`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ command: cmd }),
    });
    const data = await res.json();
    setHistory((h) => [...h, `$ ${data.command} -> ${data.output}`]);
    setCmd("");
  }

  return (
    <div style={{ background: "#020617", padding: 12, borderRadius: 6, marginTop: 12, border: "1px solid #334155" }}>
      <h3>SOC Web Terminal</h3>
      <div style={{ fontFamily: "monospace", fontSize: 12, maxHeight: 140, overflowY: "auto", marginBottom: 8 }}>
        {history.map((line, i) => <div key={i}>{line}</div>)}
      </div>
      <form onSubmit={runCmd} style={{ display: "flex", gap: 8 }}>
        <input value={cmd} onChange={(e) => setCmd(e.target.value)} placeholder="Try: status, list-devices, check-queues" style={{ flex: 1, padding: 6 }} />
        <button type="submit">Run</button>
      </form>
    </div>
  );
}