from enum import Enum
from typing import List, Optional
from pydantic import BaseModel

class Role(str, Enum):
    ADMIN = "admin"
    CTO = "cto"
    SOC_ANALYST = "soc_analyst"       # L1
    SECURITY_ENGINEER = "security_engineer"
    IT_ADMIN = "it_admin"             # Device-scoped

class UserAccount(BaseModel):
    username: str
    password: str  # Demo seeded accounts; use hashed passwords in production
    role: Role
    display_name: str
    allowed_devices: List[str]  # ["*"] for global roles, or specific DEV-XX IDs for scoped users

class LoginRequest(BaseModel):
    username: str
    password: str
    device_scope: Optional[str] = None

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: Role
    username: str
    display_name: str
    allowed_devices: List[str]
    active_device_scope: Optional[str] = None