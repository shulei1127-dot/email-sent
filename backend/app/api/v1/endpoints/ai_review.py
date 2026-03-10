from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.report import ReportDetail
from app.services.ai_review_service import AIReviewReportNotFoundError, AIReviewService

router = APIRouter()
ai_review_service = AIReviewService()


@router.post("/reports/{report_id}/submit", response_model=ReportDetail)
def submit_ai_review(report_id: int, db: Session = Depends(get_db)) -> ReportDetail:
    try:
        return ai_review_service.submit_mock_review(db, report_id)
    except AIReviewReportNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
