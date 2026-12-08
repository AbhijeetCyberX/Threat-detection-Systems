from typing import Dict, List
from app.models.device import Device
from app.models.user import Role, UserAccount

# Pre-seeded multi-role + device-scoped accounts (replace/hash for production)
DEMO_USERS: Dict[str, UserAccount] = {
    "admin_sec": UserAccount(
        username="admin_sec",
        password="Admin@123",
        role=Role.ADMIN,
        display_name="System Admin (Root)",
        allowed_devices=["*"],
    ),
    "cto_lead": UserAccount(
        username="cto_lead",
        password="Cto@123",
        role=Role.CTO,
        display_name="Chief Technology Officer",
        allowed_devices=["*"],
    ),
    "soc_l1_a": UserAccount(
        username="soc_l1_a",
        password="SocL1@123",
        role=Role.SOC_ANALYST,
        display_name="SOC Analyst L1 - Shift A",
        allowed_devices=["*"],
    ),
    "sec_eng_1": UserAccount(
        username="sec_eng_1",
        password="SecEng@123",
        role=Role.SECURITY_ENGINEER,
        display_name="Security Engineer (AppSec / Malware)",
        allowed_devices=["*"],
    ),
    "it_dev04": UserAccount(
        username="it_dev04",
        password="Dev04@123",
        role=Role.IT_ADMIN,
        display_name="IT Admin - Endpoint DEV-04",
        allowed_devices=["DEV-04"],
    ),
    "it_dev05": UserAccount(
        username="it_dev05",
        password="Dev05@123",
        role=Role.IT_ADMIN,
        display_name="IT Admin - Endpoint DEV-05",
        allowed_devices=["DEV-05"],
    ),
}

def seed_devices(count: int = 20) -> Dict[str, Device]:
    devices: Dict[str, Device] = {}
    roles = ["IT_ADMIN", "SOC_MONITORED", "APP_SERVER", "MAIL_GATEWAY", "FIREWALL_EDGE"]
    oses = ["Ubuntu 24.04 LTS", "Windows Server 2022", "Debian 12", "RHEL 9"]
    for i in range(1, count + 1):
        dev_id = f"DEV-{i:02d}"
        devices[dev_id] = Device(
            device_id=dev_id,
            hostname=f"node-{i:02d}.sentinel.local",
            ip_address=f"10.20.4.{10 + i}",
            os_type=oses[i % len(oses)],
            owner_role=roles[i % len(roles)],
            status="ONLINE",
            risk_score=15,
        )
    return devices

DEVICES_STORE: Dict[str, Device] = seed_devices(20)
ALERTS_STORE: List[dict] = []