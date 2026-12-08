SentinelCore — Threat Detection & SOC Operations

SentinelCore is a full-stack Security Operations Center (SOC) platform combining a React dashboard, a FastAPI backend with RBAC and device-scope enforcement, a Rust scanning and trace engine, and automated AI alert triage.

Key Features

Role-Based Access Control (RBAC) & Device Scoping: Supports roles such as ADMIN (Scope: ALL), SOC_ANALYST, security engineers, and scoped device accounts (such as DEV-04).

Unified Log Stream: Aggregates and filters telemetry across syslog, firewall, app, and email / phishing feeds with IP and source filtering.

Red Alerts & AI Triage Queue: Routes high-severity events (malware, phishing, exploit indicators) into L1_TRIAGE or BLACK_BOX / GREY_BOX security engineering workflows.

Rust Inspection & Trace Drawer: Provides fast analysis and trace inspection for triggered red alerts.

SOC Web Terminal: Offers a restricted sandbox terminal for allowlisted diagnostic checks and SOC filtering.

Tech Stack

Frontend: React (frontend/)

Backend: FastAPI, Python, Uvicorn (backend/app/)

Scanning & Trace Engine: Rust (rust_engine/)

Data & Security Tooling: PostgreSQL, MongoDB, Redis, pytest, bandit, cargo test

Project Structure

project K-391/
├── backend/
│   ├── app/
│   │   ├── db/
│   │   ├── models/
│   │   ├── routes/
│   │   └── services/
│   └── requirements.txt
├── frontend/
├── rust_engine/
├── scripts/
└── security_tests/


Running the Project

1. Start the Backend (Port 8000)

cd backend
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=. python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 --no-access-log


2. Start the Frontend (Port 3000)

cd frontend
npm start


Open http://localhost:3000 in your browser and sign in.

3. Simulate Telemetry & Run Security Audits

From the project root:

chmod +x scripts/*.sh security_tests/run_security_audit.sh
./scripts/simulate_devices.sh
./scripts/simulate_firewall_app_email.sh
./scripts/trigger_malware_demo.sh

source backend/.venv/bin/activate
PYTHONPATH=backend ./security_tests/run_security_audit.sh
