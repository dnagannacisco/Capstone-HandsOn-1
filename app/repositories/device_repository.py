from app.models import AlertResponse, DeviceCreate, DeviceResponse, DeviceStatus


class InMemoryDeviceRepository:
    def __init__(self) -> None:
        self._devices: dict[str, DeviceResponse] = {}
        self._alerts: list[AlertResponse] = []

    def add_device(self, device: DeviceCreate) -> DeviceResponse:
        response = DeviceResponse(**device.model_dump())
        self._devices[response.device_id] = response
        return response.model_copy()

    def list_devices(self) -> list[DeviceResponse]:
        return [d.model_copy() for d in self._devices.values()]

    def get_device(self, device_id: str) -> DeviceResponse | None:
        device = self._devices.get(device_id)
        return device.model_copy() if device else None

    def update_status(self, device_id: str, status: DeviceStatus) -> DeviceResponse:
        device = self._devices[device_id]
        updated = device.model_copy(update={"status": status})
        self._devices[device_id] = updated
        return updated.model_copy()

    def save_alert(self, alert: AlertResponse) -> None:
        self._alerts.append(alert)

    def list_alerts(self) -> list[AlertResponse]:
        return list(self._alerts)
