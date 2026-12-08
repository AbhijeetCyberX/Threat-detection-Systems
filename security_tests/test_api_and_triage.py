from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_rbac_and_device_scope_login():
    res = client.post("/auth/login", json={"username": "it_dev04", "password": "Dev04@123"})
    assert res.status_code == 200
    data = res.json()
    assert data["role"] == "it_admin"
    assert data["active_device_scope"] == "DEV-04"

def test_red_alert_malware_and_security_engineer_blackbox():
    res = client.post(
        "/logs/ingest",
        json={
            "device_id": "DEV-05",
            "source_ip": "10.20.4.15",
            "log_source": "app",
            "raw_payload": "malicious_app rogue_binary reverse_shell detected",
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["rust_analysis"]["red_alert"] is True
    assert body["triage"]["assigned_to_role"] == "Security Engineer"
    assert body["triage"]["testing_mode"] == "BLACK_BOX"
    assert len(body["rust_analysis"]["trace"]) >= 3

def test_phishing_email_routes_to_l1():
    res = client.post(
        "/logs/ingest",
        json={
            "device_id": "DEV-08",
            "source_ip": "10.20.4.18",
            "log_source": "email",
            "raw_payload": "suspicious_email phishing credential_harvest attempt",
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["rust_analysis"]["red_alert"] is True
    assert body["triage"]["assigned_to_role"] == "L1 SOC Analyst"