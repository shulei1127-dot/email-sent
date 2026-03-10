from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.repositories.report_repository import ReportRepository


@dataclass
class EmailServiceError(Exception):
    message: str

    def __str__(self) -> str:
        return self.message


class EmailReportNotFoundError(EmailServiceError):
    pass


class EmailService:
    def __init__(self, report_repository: ReportRepository | None = None) -> None:
        self.report_repository = report_repository or ReportRepository()

    def submit_mock_send(self, db: Session, report_id: int, recipient: str):
        report = self.report_repository.get(db, report_id)
        if not report:
            raise EmailReportNotFoundError("report not found")

        # TODO: replace with real email gateway integration in a later phase.
        mocked_result = f"mocked: no real email gateway connected, recipient={recipient}"
        report = self.report_repository.set_email_send_result(
            db,
            report=report,
            status="sent",
            result=mocked_result,
        )
        db.commit()
        db.refresh(report)
        return report

    def send_report_email(self, report_id: str, recipient: str) -> dict[str, str]:
        # TODO: integrate real email provider.
        return {
            "report_id": report_id,
            "recipient": recipient,
            "result": "placeholder",
            "message": "email sending not implemented yet",
        }
