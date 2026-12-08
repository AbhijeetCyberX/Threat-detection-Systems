#!/usr/bin/env bash
set -euo pipefail
API_BASE="${API_BASE:-http://localhost:8000}"

for i in $(seq -w 1 20); do
  DEV_ID="DEV-$i"
  IP="10.20.4.$((10 + 10#$i))"
  curl -sf -X POST "$API_BASE/logs/ingest" \
    -H "Content-Type: application/json" \
    -d "{\"device_id\":\"$DEV_ID\",\"source_ip\":\"$IP\",\"log_source\":\"syslog\",\"raw_payload\":\"heartbeat ok from $DEV_ID ($IP)\"}" > /dev/null
done
echo "Simulated 20 devices successfully."