from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, HTTPException
from jose import jwt
from app.config import settings
from app.db.postgres import DEMO_USERS
from app.models.user import LoginRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenResponse)
def login(req: LoginRequest):
    user = DEMO_USERS.get(req.username)
    if not user or user.password != req.password:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    scope = req.device_scope
    if "*" not in user.allowed_devices:
        if scope and scope not in user.allowed_devices:
            raise HTTPException(status_code=403, detail="Device scope not permitted for this user")
        scope = user.allowed_devices[0]

    exp = datetime.now(timezone.utc) + timedelta(minutes=settings.JWT_EXPIRE_MINUTES)
    token = jwt.encode(
        {
            "sub": user.username,
            "role": user.role.value,
            "allowed_devices": user.allowed_devices,
            "device_scope": scope,
            "exp": exp,
        },
        settings.JWT_SECRET,
        algorithm=settings.JWT_ALGORITHM,
    )
    return TokenResponse(
        access_token=token,
        role=user.role,
        username=user.username,
        display_name=user.display_name,
        allowed_devices=user.allowed_devices,
        active_device_scope=scope,
    )