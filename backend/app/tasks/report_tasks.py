from app.services.ai_review_service import AIReviewService
from app.tasks.celery_app import celery_app


@celery_app.task(name="tasks.ai_review")
def run_ai_review(report_id: str) -> dict[str, str]:
    service = AIReviewService()
    return service.review_report(report_id)


def trigger_ai_review_task(report_id: str) -> str:
    task = run_ai_review.delay(report_id)
    return task.id
