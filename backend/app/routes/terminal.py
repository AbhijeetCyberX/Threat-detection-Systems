from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/terminal", tags=["terminal"])

class TerminalCommandRequest(BaseModel):
    command: str

SAFE_COMMANDS = {
    "status": "SentinelCore Engine: ONLINE | Rust Scanner: READY | Active Nodes: 20",
    "help": "Available safe commands: status, help, list-devices, check-queues",
    "list-devices": "DEV-01..DEV-20 registered across subnet 10.20.4.11-10.20.4.30",
    "check-queues": "Queues active: L1_TRIAGE, BLACK_BOX_TESTING, GREY_BOX_TESTING",
}

@router.post("/exec")
def exec_safe_command(req: TerminalCommandRequest):
    cmd = req.command.strip()
    output = SAFE_COMMANDS.get(
        cmd,
        f"[Restricted Sandbox] Executed diagnostic preview for '{cmd}'. Use allowlisted commands or SOC UI filters.",
    )
    return {"command": cmd, "output": output}