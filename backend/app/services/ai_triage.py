from typing import Any, Dict

def ai_triage_event(normalized_log: Dict[str, Any], rust_scan: Dict[str, Any]) -> Dict[str, str]:
    category = rust_scan["threat_category"]
    severity = rust_scan["severity"]
    device_id = normalized_log["device_id"]
    source_ip = normalized_log["source_ip"]

    if category == "PHISHING_OR_SUSPICIOUS_EMAIL":
        return {
            "assigned_to_role": "L1 SOC Analyst",
            "assigned_queue": "L1_TRIAGE",
            "testing_mode": "L1_INVESTIGATION",
            "ai_summary": (
                f"AI Triage [RED ALERT]: Suspicious/phishing email activity detected on {device_id} ({source_ip}). "
                f"Routed to L1 SOC Analyst for header/sender verification, link sandboxing, and user containment."
            ),
        }

    if category in ("MALICIOUS_APP_OR_MALWARE", "BUG_OR_EXPLOIT_INDICATOR"):
        testing_mode = "GREY_BOX" if category == "BUG_OR_EXPLOIT_INDICATOR" else "BLACK_BOX"
        queue = "GREY_BOX_TESTING" if testing_mode == "GREY_BOX" else "BLACK_BOX_TESTING"
        return {
            "assigned_to_role": "Security Engineer",
            "assigned_queue": queue,
            "testing_mode": testing_mode,
            "ai_summary": (
                f"AI Triage [RED ALERT - {severity}]: {category} identified on {device_id} ({source_ip}). "
                f"Automatically assigned to Security Engineer with {testing_mode.replace('_', '-')} testing workflow."
            ),
        }

    return {
        "assigned_to_role": "L1 SOC Analyst",
        "assigned_queue": "L1_TRIAGE",
        "testing_mode": "L1_INVESTIGATION",
        "ai_summary": f"AI Triage: Standard telemetry recorded for {device_id} ({source_ip}).",
    }