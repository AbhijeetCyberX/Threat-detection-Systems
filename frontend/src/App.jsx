import React, { useEffect, useState } from "react";
import Login from "./components/Login";
import Dashboard from "./components/Dashboard";
import DeviceList from "./components/DeviceList";
import LogExplorer from "./components/LogExplorer";
import AlertCenter from "./components/AlertCenter";
import RustTraceDrawer from "./components/RustTraceDrawer";
import WebTerminal from "./components/WebTerminal";

const API_BASE = process.env.REACT_APP_API_BASE || "http://localhost:8000";

export default function App() {
  const [session, setSession] = useState(null);
  const [devices, setDevices] = useState([]);
  const [logs, setLogs] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [selectedDevice, setSelectedDevice] = useState("");
  const [sourceFilter, setSourceFilter] = useState("");
  const [inspectedAlert, setInspectedAlert] = useState(null);

  async function refreshData(currentSession = session, dev = selectedDevice, src = sourceFilter) {
    if (!currentSession) return;
    const headers = {
      "role": currentSession.role,
      ...(currentSession.active_device_scope ? { "device-scope": currentSession.active_device_scope } : {}),
    };
    const [devRes, logRes, alertRes] = await Promise.all([
      fetch(`${API_BASE}/devices`, { headers }),
      fetch(`${API_BASE}/logs?${dev ? `device_id=${dev}&` : ""}${src ? `log_source=${src}` : ""}`, { headers }),
      fetch(`${API_BASE}/alerts`, { headers }),
    ]);
    setDevices((await devRes.json()).devices || []);
    setLogs((await logRes.json()).logs || []);
    setAlerts((await alertRes.json()).alerts || []);
  }

  useEffect(() => {
    if (!session) return;
    refreshData(session, selectedDevice, sourceFilter);
    const id = setInterval(() => refreshData(session, selectedDevice, sourceFilter), 3000);
    return () => clearInterval(id);
  }, [session, selectedDevice, sourceFilter]);

  if (!session) {
    return <Login apiBase={API_BASE} onLoggedIn={(s) => setSession(s)} />;
  }

  return (
    <div style={{ minHeight: "100vh", background: "#0b1120", color: "#f8fafc", padding: 20 }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 14 }}>
        <h2>SentinelCore Threat Detection & SOC Operations</h2>
        <div>
          <span style={{ marginRight: 12 }}>{session.display_name} ({session.role})</span>
          <button onClick={() => setSession(null)}>Logout</button>
        </div>
      </div>

      <Dashboard session={session} devices={devices} logs={logs} alerts={alerts} />

      <div style={{ display: "grid", gridTemplateColumns: "300px 1fr", gap: 14 }}>
        <DeviceList devices={devices} selectedDevice={selectedDevice} onSelectDevice={setSelectedDevice} />
        <div>
          <LogExplorer logs={logs} onFilterSource={setSourceFilter} />
          <AlertCenter alerts={alerts} onInspectAlert={setInspectedAlert} />
          <WebTerminal apiBase={API_BASE} />
        </div>
      </div>

      <RustTraceDrawer alert={inspectedAlert} onClose={() => setInspectedAlert(null)} />
    </div>
  );
}