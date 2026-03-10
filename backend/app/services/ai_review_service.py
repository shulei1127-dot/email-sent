from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.repositories.report_repository import ReportRepository


@dataclass
class AIReviewServiceError(Exception):
    message: str

    def __str__(self) -> str:
        return self.message


class AIReviewReportNotFoundError(AIReviewServiceError):
    pass


class AIReviewService:
    def __init__(self, report_repository: ReportRepository | None = None) -> None:
        self.report_repository = report_repository or ReportRepository()

    def submit_mock_review(self, db: Session, report_id: int):
        report = self.report_repository.get(db, report_id)
        if not report:
            raise AIReviewReportNotFoundError("report not found")

        # TODO: replace with async real AI review workflow.
        mocked_result = "mocked: no real AI provider connected"
        report = self.report_repository.set_ai_review_result(
            db,
            report=report,
            status="reviewed",
            result=mocked_result,
        )
        db.commit()
        db.refresh(report)
        return report

    def review_report(self, report_id: str) -> dict[str, str]:
        # TODO: integrate real AI review provider.
        return {
            "report_id": report_id,
            "result": "placeholder",
            "message": "ai review not implemented yet",
        }
