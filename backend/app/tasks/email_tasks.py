from app.services.email_service import EmailService
from app.tasks.celery_app import celery_app


@celery_app.task(name="tasks.send_email")
def send_report_email(report_id: str, recipient: str) -> dict[str, str]:
    service = EmailService()
    return service.send_report_email(report_id, recipient)


def trigger_email_task(report_id: str, recipient: str) -> str:
    task = send_report_email.delay(report_id, recipient)
    return task.id
