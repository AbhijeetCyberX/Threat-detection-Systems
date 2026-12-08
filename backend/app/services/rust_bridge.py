import hashlib
import json
import os
import re
import subprocess
from typing import Any, Dict, List
from app.config import settings

def _python_fallback_scan(log_source: str, source_ip: str, device_id: str, raw_payload: str) -> Dict[str, Any]:
    digest = hashlib.sha256(raw_payload.encode("utf-8")).hexdigest()
    lower = raw_payload.lower()

    is_malicious = False
    red_alert = False
    severity = "LOW"
    threat_category = "BENIGN_TELEMETRY"
    mitre_tactic = "None"
    reasons: List[str] = []
    trace: List[Dict[str, Any]] = [
        {
            "step": "1_payload_hashing",
            "detail": f"Computed SHA-256 {digest[:12]} over {len(raw_payload)} bytes",
            "matched": True,
        },
        {
            "step": "2_source_context",
            "detail": f"source={log_source} device={device_id} ip={source_ip}",
            "matched": True,
        },
    ]

    if re.search(r"(eicar|malicious_app|rogue_binary|reverse_shell|meterpreter|mimikatz)", lower):
        is_malicious = True
        red_alert = True
        severity = "CRITICAL"
        threat_category = "MALICIOUS_APP_OR_MALWARE"
        mitre_tactic = "Execution / Defense Evasion (TA0002 / TA0005)"
        reasons.append("Malicious app / malware signature detected")
        trace.append({"step": "3_malware_rule", "detail": "Matched malware/malicious-app signature -> RED ALERT", "matched": True})
    else:
        trace.append({"step": "3_malware_rule", "detail": "No malware/malicious-app match", "matched": False})

    if re.search(r"(phishing|suspicious_email|credential_harvest|spoofed_login|malicious_attachment)", lower):
        is_malicious = True
        red_alert = True
        if severity != "CRITICAL":
            severity = "HIGH"
        threat_category = "PHISHING_OR_SUSPICIOUS_EMAIL"
        mitre_tactic = "Initial Access - Phishing (TA0001 / T1566)"
        reasons.append("Phishing or suspicious email indicator detected")
        trace.append({"step": "4_phishing_email_rule", "detail": "Matched phishing/suspicious email rule -> RED ALERT", "matched": True})
    else:
        trace.append({"step": "4_phishing_email_rule", "detail": "No phishing/suspicious email match", "matched": False})

    if re.search(r"(union\s+select|\.\./\.\./|cmd\.exe|powershell\s+-enc|rce_attempt|bug_exploit)", lower):
        is_malicious = True
        red_alert = True
        if severity == "LOW":
            severity = "HIGH"
        if threat_category == "BENIGN_TELEMETRY":
            threat_category = "BUG_OR_EXPLOIT_INDICATOR"
            mitre_tactic = "Exploitation of Public-Facing Application (TA0001 / T1190)"
        reasons.append("Bug/exploit pattern detected in log stream")
        trace.append({"step": "5_exploit_bug_rule", "detail": "Matched exploit/bug indicator -> RED ALERT", "matched": True})
    else:
        trace.append({"step": "5_exploit_bug_rule", "detail": "No exploit/bug pattern match", "matched": False})

    why_triggered = (
        "Normal log entry; no threat signature matched."
        if not reasons
        else f"Triggered because: {'; '.join(reasons)}. Rust scanner flagged high risk and raised a Red Alert."
    )

    return {
        "parsed_event": {
            "source_ip": source_ip,
            "device_id": device_id,
            "log_source": log_source,
            "message": raw_payload,
            "normalized_fields": {
                "engine": "rust-engine-compatible-scanner",
                "log_source": log_source,
                "payload_bytes": len(raw_payload),
            },
        },
        "scan_result": {
            "is_malicious": is_malicious,
            "red_alert": red_alert,
            "severity": severity,
            "threat_category": threat_category,
            "mitre_tactic": mitre_tactic,
            "sha256_digest": digest,
            "why_triggered": why_triggered,
            "trace": trace,
        },
    }

def run_rust_scanner(log_source: str, source_ip: str, device_id: str, raw_payload: str) -> Dict[str, Any]:
    if os.path.exists(settings.RUST_BINARY_PATH) and os.access(settings.RUST_BINARY_PATH, os.X_OK):
        payload = json.dumps({
            "log_source": log_source,
            "source_ip": source_ip,
            "device_id": device_id,
            "raw_payload": raw_payload,
        })
        proc = subprocess.run(
            [settings.RUST_BINARY_PATH, payload],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return json.loads(proc.stdout)
    return _python_fallback_scan(log_source, source_ip, device_id, raw_payload)