from datetime import datetime

from pydantic import BaseModel


class DeviceBase(BaseModel):
    customer_id: int
    device_code: str
    name: str
    location: str | None = None


class DeviceCreate(DeviceBase):
    pass


class DeviceRead(DeviceBase):
    id: int
    created_at: datetime

    model_config = {"from_attributes": True}
