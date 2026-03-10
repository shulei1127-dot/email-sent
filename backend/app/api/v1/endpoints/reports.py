from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.report import ReportCreate, ReportDetail, ReportSummary
from app.services.report_service import (
    ReportAlreadyExistsError,
    ReportDependencyNotFoundError,
    ReportService,
)

router = APIRouter()
report_service = ReportService()


@router.post("/upload")
async def upload_report(file: UploadFile = File(...)) -> dict[str, str]:
    # TODO: persist file to object storage or local storage.
    return {"message": "upload placeholder", "filename": file.filename or "unknown"}


@router.post("", response_model=ReportDetail, status_code=status.HTTP_201_CREATED)
def create_report(payload: ReportCreate, db: Session = Depends(get_db)) -> ReportDetail:
    try:
        report = report_service.create_report(db, payload)
    except ReportAlreadyExistsError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except ReportDependencyNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="invalid report payload") from exc
    return report


@router.get("", response_model=list[ReportSummary])
def list_reports(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
) -> list[ReportSummary]:
    return report_service.list_reports(db, limit=limit, offset=offset)


@router.get("/{report_id}", response_model=ReportDetail)
def get_report(report_id: int, db: Session = Depends(get_db)) -> ReportDetail:
    report = report_service.get_report(db, report_id)
    if not report:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="report not found")
    return report
