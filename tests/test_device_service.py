import pytest

from app.models import DeviceCreate
from app.repositories.device_repository import InMemoryDeviceRepository
from app.services.device_service import (
    DeviceAlreadyExistsError, DeviceNotFoundError, DeviceService,
)


def make_device(device_id: str, status: str = "online") -> DeviceCreate:
    return DeviceCreate(
        device_id=device_id,
        name=device_id,
        device_type="router",
        ip_address="192.168.10.1",
        status=status,
    )


@pytest.fixture
def service() -> DeviceService:
    return DeviceService(InMemoryDeviceRepository())


def test_register_device(service):
    device = service.register(make_device("RTR-101"))
    assert device.device_id == "RTR-101"
    assert device.status == "online"


def test_duplicate_device_raises(service):
    service.register(make_device("RTR-101"))
    with pytest.raises(DeviceAlreadyExistsError):
        service.register(make_device("RTR-101"))


def test_missing_device_raises(service):
    with pytest.raises(DeviceNotFoundError):
        service.get("missing")


def test_initial_offline_registration_no_alert(service):
    service.register(make_device("RTR-101", status="offline"))
    assert len(service._repository.list_alerts()) == 0


def test_online_to_offline_creates_one_alert(service):
    service.register(make_device("RTR-101"))
    service.update_status("RTR-101", "offline")
    alerts = service._repository.list_alerts()
    assert len(alerts) == 1
    assert alerts[0].device_id == "RTR-101"


def test_repeated_offline_no_new_alert(service):
    service.register(make_device("RTR-101"))
    service.update_status("RTR-101", "offline")
    service.update_status("RTR-101", "offline")
    assert len(service._repository.list_alerts()) == 1
