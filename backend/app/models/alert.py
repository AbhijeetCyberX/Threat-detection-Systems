from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field

class AlertTicket(BaseModel):
    alert_id: str
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    device_id: str
    source_ip: str
    log_source: str
    severity: str
    red_alert: bool
    threat_category: str
    mitre_tactic: str
    assigned_to_role: str          # "L1 SOC Analyst" | "Security Engineer"
    assigned_queue: str            # "L1_TRIAGE" | "BLACK_BOX_TESTING" | "GREY_BOX_TESTING"
    testing_mode: str              # "BLACK_BOX" | "GREY_BOX" | "L1_INVESTIGATION"
    ai_summary: str
    rust_why_triggered: str
    rust_trace: List[Dict[str, Any]]
    status: str = "OPEN"
    notes: Optional[str] = None