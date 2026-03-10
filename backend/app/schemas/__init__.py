from app.schemas.customer import CustomerCreate, CustomerRead
from app.schemas.device import DeviceCreate, DeviceRead
from app.schemas.inspector import InspectorCreate, InspectorRead
from app.schemas.report import ReportCreate, ReportDetail, ReportSummary
from app.schemas.user import UserCreate, UserRead

__all__ = [
    "UserCreate",
    "UserRead",
    "CustomerCreate",
    "CustomerRead",
    "DeviceCreate",
    "DeviceRead",
    "InspectorCreate",
    "InspectorRead",
    "ReportCreate",
    "ReportSummary",
    "ReportDetail",
]
