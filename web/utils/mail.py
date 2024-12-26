from django.conf import settings
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from celery import shared_task
import logging

logger = logging.getLogger(__name__)


@shared_task(
    bind=True,
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 3},
    name="utils.mail.send_email_task",
)
def send_email_task(self, to_email, subject, html_content):
    """
    Celery task to send email via SendGrid
    Includes automatic retry with exponential backoff
    """
    message = Mail(
        from_email="help@taprootplus.org",
        to_emails=to_email,
        subject=subject,
        html_content=html_content,
    )
    try:
        sg = SendGridAPIClient(settings.SENDGRID_API_KEY)
        response = sg.send(message)
        return response.status_code
    except Exception as e:
        logger.error(f"Error sending email: {str(e)}")
        raise  # This will trigger the retry mechanism


def send_email(to_email, subject, html_content):
    """
    Helper function to queue email sending task
    Returns True if the task was successfully queued, False otherwise
    """
    try:
        send_email_task.delay(to_email, subject, html_content)
        return True
    except Exception as e:
        logger.error(f"Failed to queue email task: {str(e)}")
        return False
