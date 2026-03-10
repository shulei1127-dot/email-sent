from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.repositories.customer_repository import CustomerRepository
from app.repositories.device_repository import DeviceRepository
from app.repositories.inspector_repository import InspectorRepository
from app.repositories.report_repository import ReportRepository
from app.repositories.user_repository import UserRepository
from app.schemas.report import ReportCreate


@dataclass
class ReportServiceError(Exception):
    message: str

    def __str__(self) -> str:
        return self.message


class ReportAlreadyExistsError(ReportServiceError):
    pass


class ReportDependencyNotFoundError(ReportServiceError):
    pass


class ReportService:
    def __init__(
        self,
        repository: ReportRepository | None = None,
        customer_repository: CustomerRepository | None = None,
        device_repository: DeviceRepository | None = None,
        inspector_repository: InspectorRepository | None = None,
        user_repository: UserRepository | None = None,
    ) -> None:
        self.repository = repository or ReportRepository()
        self.customer_repository = customer_repository or CustomerRepository()
        self.device_repository = device_repository or DeviceRepository()
        self.inspector_repository = inspector_repository or InspectorRepository()
        self.user_repository = user_repository or UserRepository()

    def create_report(self, db: Session, payload: ReportCreate):
        if self.repository.get_by_report_no(db, payload.report_no):
            raise ReportAlreadyExistsError(f"report_no '{payload.report_no}' already exists")

        if not self.customer_repository.get(db, payload.customer_id):
            raise ReportDependencyNotFoundError(f"customer_id '{payload.customer_id}' not found")
        if not self.device_repository.get(db, payload.device_id):
            raise ReportDependencyNotFoundError(f"device_id '{payload.device_id}' not found")
        if not self.inspector_repository.get(db, payload.inspector_id):
            raise ReportDependencyNotFoundError(f"inspector_id '{payload.inspector_id}' not found")
        if payload.created_by_user_id is not None and not self.user_repository.get(db, payload.created_by_user_id):
            raise ReportDependencyNotFoundError(
                f"created_by_user_id '{payload.created_by_user_id}' not found"
            )

        report = self.repository.create(db, **payload.model_dump())
        db.commit()
        db.refresh(report)
        return report

    def list_reports(self, db: Session, limit: int = 100, offset: int = 0):
        return self.repository.list_reports(db, limit=limit, offset=offset)

    def get_report(self, db: Session, report_id: int):
        return self.repository.get(db, report_id)
