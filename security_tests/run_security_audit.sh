#!/usr/bin/env bash
export PYTHONPATH=backend
set -euo pipefail

cd "$(dirname "$0")/.."
pytest security_tests/test_api_and_triage.py -v
bandit -r backend/app -ll
if [ -d rust_engine ]; then
  (cd rust_engine && cargo test)
fi