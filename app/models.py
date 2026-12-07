from datetime import datetime
from ipaddress import ip_address
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

DeviceStatus = Literal["online", "offline"]


class DeviceCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    device_id: str = Field(min_length=1, max_length=100)
    name: str = Field(min_length=1, max_length=200)
    device_type: Literal["router", "switch", "server"]
    ip_address: str
    status: DeviceStatus = "online"

    @field_validator("ip_address")
    @classmethod
    def validate_ip_address(cls, value: str) -> str:
        return str(ip_address(value))


class DeviceResponse(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    device_id: str
    name: str
    device_type: Literal["router", "switch", "server"]
    ip_address: str
    status: DeviceStatus


class StatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: DeviceStatus


class AlertResponse(BaseModel):
    device_id: str
    message: str
    timestamp: datetime
