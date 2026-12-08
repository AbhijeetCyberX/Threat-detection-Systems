from fastapi import APIRouter
from pydantic import BaseModel
from app.services.ai_triage import ai_triage_event
from app.services.rust_bridge import run_rust_scanner

router = APIRouter(prefix="/triage", tags=["triage"])

class TriageCheckRequest(BaseModel):
    device_id: str = "DEV-04"
    source_ip: str = "10.20.4.14"
    log_source: str = "app"
    raw_payload: str

@router.post("/evaluate")
def evaluate_threat(req: TriageCheckRequest):
    rust_out = run_rust_scanner(req.log_source, req.source_ip, req.device_id, req.raw_payload)
    norm_stub = {"device_id": req.device_id, "source_ip": req.source_ip, "log_source": req.log_source}
    triage = ai_triage_event(norm_stub, rust_out["scan_result"])
    return {
        "rust_scan": rust_out["scan_result"],
        "triage_assignment": triage,
    }