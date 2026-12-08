import React, { useState } from "react";

const SAMPLE_ACCOUNTS = [
  { label: "Admin (admin_sec)", username: "admin_sec", password: "Admin@123", scope: "" },
  { label: "CTO (cto_lead)", username: "cto_lead", password: "Cto@123", scope: "" },
  { label: "SOC Analyst L1 (soc_l1_a)", username: "soc_l1_a", password: "SocL1@123", scope: "" },
  { label: "Security Engineer (sec_eng_1)", username: "sec_eng_1", password: "SecEng@123", scope: "" },
  { label: "IT Admin DEV-04 (it_dev04)", username: "it_dev04", password: "Dev04@123", scope: "DEV-04" },
  { label: "IT Admin DEV-05 (it_dev05)", username: "it_dev05", password: "Dev05@123", scope: "DEV-05" },
];

export default function Login({ apiBase, onLoggedIn }) {
  const [username, setUsername] = useState("soc_l1_a");
  const [password, setPassword] = useState("SocL1@123");
  const [deviceScope, setDeviceScope] = useState("");
  const [error, setError] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    const res = await fetch(`${apiBase}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        username,
        password,
        device_scope: deviceScope || null,
      }),
    });
    const data = await res.json();
    if (!res.ok) {
      setError(data.detail || "Login failed");
      return;
    }
    onLoggedIn(data);
  }

  return (
    <div style={{ maxWidth: 440, margin: "40px auto", padding: 24, border: "1px solid #334155", borderRadius: 8, background: "#0f172a", color: "#f8fafc" }}>
      <h2>SentinelCore SOC Login</h2>
      <p style={{ color: "#94a3b8", fontSize: 13 }}>Quick-fill demo accounts for RBAC & device-scoped testing:</p>
      <div style={{ display: "flex", flexWrap: "wrap", gap: 6, marginBottom: 14 }}>
        {SAMPLE_ACCOUNTS.map((acc) => (
          <button
            key={acc.username}
            type="button"
            onClick={() => {
              setUsername(acc.username);
              setPassword(acc.password);
              setDeviceScope(acc.scope);
            }}
            style={{ fontSize: 11, padding: "4px 8px", cursor: "pointer" }}
          >
            {acc.label}
          </button>
        ))}
      </div>
      <form onSubmit={handleSubmit}>
        <div style={{ marginBottom: 10 }}>
          <label>Username</label>
          <input value={username} onChange={(e) => setUsername(e.target.value)} style={{ width: "100%", padding: 8 }} />
        </div>
        <div style={{ marginBottom: 10 }}>
          <label>Password</label>
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} style={{ width: "100%", padding: 8 }} />
        </div>
        <div style={{ marginBottom: 12 }}>
          <label>Device Scope (optional, e.g., DEV-04)</label>
          <input value={deviceScope} onChange={(e) => setDeviceScope(e.target.value)} style={{ width: "100%", padding: 8 }} />
        </div>
        {error && <div style={{ color: "#f87171", marginBottom: 10 }}>{error}</div>}
        <button type="submit" style={{ width: "100%", padding: 10, background: "#dc2626", color: "#fff", border: "none", borderRadius: 4, cursor: "pointer" }}>
          Sign In
        </button>
      </form>
    </div>
  );
}