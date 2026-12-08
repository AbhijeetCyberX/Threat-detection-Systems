from typing import Optional
from fastapi import APIRouter, Header
from app.db.broker import publish_event
from app.db.mongo import LOGS_STORE
from app.models.log_entry import LogIngestRequest
from app.services.ai_triage import ai_triage_event
from app.services.assignment import create_alert_if_needed
from app.services.normalizer import normalize_log
from app.services.rust_bridge import run_rust_scanner

router = APIRouter(prefix="/logs", tags=["logs"])

@router.post("/ingest")
def ingest_log(entry: LogIngestRequest):
    rust_out = run_rust_scanner(
        log_source=entry.log_source,
        source_ip=entry.source_ip,
        device_id=entry.device_id,
        raw_payload=entry.raw_payload,
    )
    norm = normalize_log(
        source_ip=entry.source_ip,
        device_id=entry.device_id,
        log_source=entry.log_source,
        raw_payload=entry.raw_payload,
        rust_output=rust_out,
        timestamp=entry.timestamp,
    )
    norm_dict = norm.model_dump()
    LOGS_STORE.insert(0, norm_dict)
    publish_event("logs.normalized", norm_dict)

    triage = ai_triage_event(norm_dict, rust_out["scan_result"])
    alert = create_alert_if_needed(norm_dict, rust_out["scan_result"], triage)
    if alert:
        publish_event("alerts.red_alert", alert)

    return {
        "log": norm_dict,
        "rust_analysis": rust_out["scan_result"],
        "triage": triage,
        "alert_created": alert,
    }

@router.get("")
def get_logs(
    device_id: Optional[str] = None,
    source_ip: Optional[str] = None,
    log_source: Optional[str] = None,
    role: Optional[str] = Header(default="admin"),
    device_scope: Optional[str] = Header(default=None),
):
    items = LOGS_STORE
    if role == "it_admin" and device_scope:
        items = [x for x in items if x["device_id"] == device_scope]
    if device_id:
        items = [x for x in items if x["device_id"] == device_id]
    if source_ip:
        items = [x for x in items if x["source_ip"] == source_ip]
    if log_source:
        items = [x for x in items if x["log_source"] == log_source]
    return {"count": len(items), "logs": items}