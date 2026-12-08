from typing import Optional
from fastapi import APIRouter, Header
from app.db.postgres import ALERTS_STORE

router = APIRouter(prefix="/alerts", tags=["alerts"])

@router.get("")
def list_alerts(
    red_only: bool = False,
    assigned_to_role: Optional[str] = None,
    testing_mode: Optional[str] = None,
    role: Optional[str] = Header(default="admin"),
    device_scope: Optional[str] = Header(default=None),
):
    items = ALERTS_STORE
    if role == "it_admin" and device_scope:
        items = [a for a in items if a["device_id"] == device_scope]
    if red_only:
        items = [a for a in items if a["red_alert"]]
    if assigned_to_role:
        items = [a for a in items if a["assigned_to_role"] == assigned_to_role]
    if testing_mode:
        items = [a for a in items if a["testing_mode"] == testing_mode]
    return {"count": len(items), "alerts": items}