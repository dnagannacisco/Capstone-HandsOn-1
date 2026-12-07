from fastapi import APIRouter, HTTPException, status

from app.models import AlertResponse, DeviceCreate, DeviceResponse, StatusUpdate
from app.repositories.device_repository import InMemoryDeviceRepository
from app.services.device_service import (
    DeviceAlreadyExistsError, DeviceNotFoundError, DeviceService,
)

router = APIRouter()

repository = InMemoryDeviceRepository()
service = DeviceService(repository)


@router.post("/devices", status_code=status.HTTP_201_CREATED, response_model=DeviceResponse)
def create_device(device: DeviceCreate) -> DeviceResponse:
    try:
        return service.register(device)
    except DeviceAlreadyExistsError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("/devices", response_model=list[DeviceResponse])
def list_devices() -> list[DeviceResponse]:
    return service.list()


@router.get("/devices/{device_id}", response_model=DeviceResponse)
def get_device(device_id: str) -> DeviceResponse:
    try:
        return service.get(device_id)
    except DeviceNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.patch("/devices/{device_id}/status", response_model=DeviceResponse)
def update_device_status(device_id: str, update: StatusUpdate) -> DeviceResponse:
    try:
        return service.update_status(device_id, update.status)
    except DeviceNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/alerts", response_model=list[AlertResponse])
def list_alerts() -> list[AlertResponse]:
    return repository.list_alerts()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
