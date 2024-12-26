from celery import shared_task
from typing import Dict, Any
from django.conf import settings
from mixpanel import Mixpanel


mp = Mixpanel(settings.MIXPANEL_TOKEN)

@shared_task(max_retries=3)
def identify_user_task(user_id: int, properties: Dict[str, Any]) -> None:
    try:
        mp.people_set(str(user_id), properties)
    except Exception as e:
        # Retry with exponential backoff
        identify_user_task.retry(exc=e, countdown=2 ** identify_user_task.request.retries) # type: ignore

@shared_task(max_retries=3)
def track_event_task(user_id: str, event_name: str, properties: Dict[str, Any]) -> None:
    try:
        mp.track(str(user_id), event_name, properties)
    except Exception as e:
        track_event_task.retry(exc=e, countdown=2 ** track_event_task.request.retries)
