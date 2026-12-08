from typing import Optional
from fastapi import APIRouter, Header
from app.db.postgres import DEVICES_STORE

router = APIRouter(prefix="/devices", tags=["devices"])

@router.get("")
def list_devices(
    role: Optional[str] = Header(default="admin"),
    device_scope: Optional[str] = Header(default=None),
):
    devices = list(DEVICES_STORE.values())
    if role == "it_admin" and device_scope:
        devices = [d for d in devices if d.device_id == device_scope]
    return {"count": len(devices), "devices": [d.model_dump() for d in devices]}