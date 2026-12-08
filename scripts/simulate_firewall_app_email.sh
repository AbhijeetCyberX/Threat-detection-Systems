#!/usr/bin/env bash
set -euo pipefail
API_BASE="${API_BASE:-http://localhost:8000}"

curl -sf -X POST "$API_BASE/logs/ingest" \
  -H "Content-Type: application/json" \
  -d '{"device_id":"DEV-02","source_ip":"10.20.4.12","log_source":"firewall","raw_payload":"DROP TCP src=198.51.100.44 dst=10.20.4.12 dport=445 reason=lateral_scan"}' > /dev/null

curl -sf -X POST "$API_BASE/logs/ingest" \
  -H "Content-Type: application/json" \
  -d '{"device_id":"DEV-04","source_ip":"10.20.4.14","log_source":"app","raw_payload":"auth-service exception: union select username,password from users -- rce_attempt"}' > /dev/null

curl -sf -X POST "$API_BASE/logs/ingest" \
  -H "Content-Type: application/json" \
  -d '{"device_id":"DEV-07","source_ip":"10.20.4.17","log_source":"email","raw_payload":"suspicious_email urgent password reset credential_harvest link=http://login-verify-example.invalid"}' > /dev/null

echo "Ingested firewall, app, and suspicious/phishing email logs."