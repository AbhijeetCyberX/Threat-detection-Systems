import uuid
from typing import Any, Dict, Optional
from app.models.log_entry import NormalizedLog

def normalize_log(
    source_ip: str,
    device_id: str,
    log_source: str,
    raw_payload: str,
    rust_output: Dict[str, Any],
    timestamp: Optional[str] = None,
) -> NormalizedLog:
    scan = rust_output["scan_result"]
    parsed = rust_output["parsed_event"]
    kwargs: Dict[str, Any] = {
        "log_id": f"LOG-{uuid.uuid4().hex[:10].upper()}",
        "source_ip": source_ip,
        "device_id": device_id,
        "log_source": log_source.lower(),
        "event_category": scan["threat_category"],
        "severity": scan["severity"],
        "red_alert": scan["red_alert"],
        "raw_payload": raw_payload,
        "normalized_fields": {
            **parsed.get("normalized_fields", {}),
            "sha256": scan["sha256_digest"],
        },
        "mitre_tactic": scan["mitre_tactic"],
    }
    if timestamp:
        kwargs["timestamp"] = timestamp
    return NormalizedLog(**kwargs)