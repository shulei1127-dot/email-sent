from datetime import date, datetime

from pydantic import BaseModel


class ReportBase(BaseModel):
    report_no: str
    title: str
    customer_id: int
    device_id: int
    inspector_id: int
    inspection_date: date | None = None
    status: str = "uploaded"
    file_path: str | None = None
    notes: str | None = None


class ReportCreate(ReportBase):
    created_by_user_id: int | None = None


class ReportSummary(BaseModel):
    id: int
    report_no: str
    title: str
    status: str
    ai_review_status: str
    email_send_status: str
    inspection_date: date | None = None

    model_config = {"from_attributes": True}


class ReportDetail(ReportBase):
    id: int
    created_by_user_id: int | None = None
    ai_review_status: str
    ai_review_result: str | None = None
    email_send_status: str
    email_send_result: str | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
