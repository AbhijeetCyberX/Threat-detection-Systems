from pydantic import BaseModel

class Device(BaseModel):
    device_id: str
    hostname: str
    ip_address: str
    os_type: str
    owner_role: str
    status: str = "ONLINE"
    risk_score: int = 10