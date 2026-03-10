from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.device import Device
from app.repositories.base_repository import BaseRepository


class DeviceRepository(BaseRepository[Device]):
    def __init__(self) -> None:
        super().__init__(Device)

    def get_by_device_code(self, db: Session, device_code: str) -> Device | None:
        stmt = select(Device).where(Device.device_code == device_code)
        return db.scalar(stmt)
