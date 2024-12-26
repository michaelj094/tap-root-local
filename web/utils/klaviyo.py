from klaviyo_api import KlaviyoAPI
from django.conf import settings

klaviyo = KlaviyoAPI(
    settings.KLAVIYO_API_KEY, max_delay=60, max_retries=3, test_host=None
)
