from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.report import ReportDetail
from app.services.email_service import EmailReportNotFoundError, EmailService

router = APIRouter()
email_service = EmailService()


class SendReportEmailRequest(BaseModel):
    recipient: EmailStr | None = None


@router.post("/reports/{report_id}/send", response_model=ReportDetail)
def send_email(report_id: int, payload: SendReportEmailRequest, db: Session = Depends(get_db)) -> ReportDetail:
    recipient = payload.recipient or "mock-recipient@example.com"
    try:
        return email_service.submit_mock_send(db, report_id, recipient)
    except EmailReportNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
