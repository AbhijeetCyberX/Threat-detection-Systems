from datetime import datetime, timezone
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field

class LogIngestRequest(BaseModel):
    source_ip: str
    device_id: str
    log_source: str  # firewall | app | email | syslog | winevent | cef
    raw_payload: str
    timestamp: Optional[str] = None

class NormalizedLog(BaseModel):
    log_id: str
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    source_ip: str
    device_id: str
    log_source: str
    event_category: str
    severity: str
    red_alert: bool
    raw_payload: str
    normalized_fields: Dict[str, Any]
    mitre_tactic: str