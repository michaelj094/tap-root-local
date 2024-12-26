from django.conf import settings

def gtm_processor(request):
    return {'GTM_ID': settings.GTM_ID}
