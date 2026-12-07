from datetime import datetime, timezone

from app.repositories.device_repository import InMemoryDeviceRepository


def create_offline_alert(repository: InMemoryDeviceRepository, device_id: str) -> None:
    alert_response = {
        "device_id": device_id,
        "message": f"Device {device_id} went offline",
        "timestamp": datetime.now(timezone.utc),
    }
    from app.models import AlertResponse
    repository.save_alert(AlertResponse(**alert_response))
