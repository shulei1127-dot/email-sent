from app.repositories.customer_repository import CustomerRepository
from app.repositories.device_repository import DeviceRepository
from app.repositories.inspector_repository import InspectorRepository
from app.repositories.report_repository import ReportRepository
from app.repositories.user_repository import UserRepository

__all__ = [
    "UserRepository",
    "CustomerRepository",
    "DeviceRepository",
    "InspectorRepository",
    "ReportRepository",
]
