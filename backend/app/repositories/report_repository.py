from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.report import Report
from app.repositories.base_repository import BaseRepository


class ReportRepository(BaseRepository[Report]):
    def __init__(self) -> None:
        super().__init__(Report)

    def get_by_report_no(self, db: Session, report_no: str) -> Report | None:
        stmt = select(Report).where(Report.report_no == report_no)
        return db.scalar(stmt)

    def list_reports(self, db: Session, limit: int = 100, offset: int = 0) -> list[Report]:
        stmt = select(Report).order_by(Report.id.desc()).offset(offset).limit(limit)
        return list(db.scalars(stmt).all())

    def set_ai_review_result(self, db: Session, report: Report, status: str, result: str | None) -> Report:
        report.ai_review_status = status
        report.ai_review_result = result
        db.add(report)
        db.flush()
        return report

    def set_email_send_result(self, db: Session, report: Report, status: str, result: str | None) -> Report:
        report.email_send_status = status
        report.email_send_result = result
        db.add(report)
        db.flush()
        return report
