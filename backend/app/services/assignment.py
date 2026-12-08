import uuid
from typing import Any, Dict
from app.db.postgres import ALERTS_STORE, DEVICES_STORE
from app.models.alert import AlertTicket

def create_alert_if_needed(
    normalized_log: Dict[str, Any],
    rust_scan: Dict[str, Any],
    triage: Dict[str, str],
) -> Dict[str, Any] | None:
    if not rust_scan.get("red_alert"):
        return None

    dev_id = normalized_log["device_id"]
    if dev_id in DEVICES_STORE:
        DEVICES_STORE[dev_id].risk_score = min(100, DEVICES_STORE[dev_id].risk_score + 45)
        DEVICES_STORE[dev_id].status = "ALERT"

    ticket = AlertTicket(
        alert_id=f"ALT-{uuid.uuid4().hex[:8].upper()}",
        device_id=dev_id,
        source_ip=normalized_log["source_ip"],
        log_source=normalized_log["log_source"],
        severity=rust_scan["severity"],
        red_alert=True,
        threat_category=rust_scan["threat_category"],
        mitre_tactic=rust_scan["mitre_tactic"],
        assigned_to_role=triage["assigned_to_role"],
        assigned_queue=triage["assigned_queue"],
        testing_mode=triage["testing_mode"],
        ai_summary=triage["ai_summary"],
        rust_why_triggered=rust_scan["why_triggered"],
        rust_trace=rust_scan["trace"],
    )
    record = ticket.model_dump()
    ALERTS_STORE.insert(0, record)
    return record