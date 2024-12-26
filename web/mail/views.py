from django.http import HttpResponse
from .models import TransactionalSubscription
from django.urls import reverse
from django.contrib.auth.tokens import default_token_generator
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from utils.mail import send_email
from django.conf import settings
from django.template.loader import render_to_string
from marketing.views import create_klaviyo_profile
from utils.klaviyo import klaviyo


def has_klaviyo_attribute(email, attribute):
    try:
        profile = klaviyo.Profiles.get_profile_by_email(email)
        attribute_value = profile.get('data', {}).get('attributes', {}).get('properties', {}).get(attribute, False)
        
        return attribute_value is True
    except Exception as e:
        return False


def update_email_preferences(request):
    list = request.POST.get("list")
    value = request.POST.get(list)

    if any(list == choice[0] for choice in TransactionalSubscription.EMAIL_LIST_CHOICES):
        transactional_subscription, created = TransactionalSubscription.objects.get_or_create(user=request.user, email_list=list)
        
        if value and value == "on":
            transactional_subscription.enabled = True
        else:
            transactional_subscription.enabled = False

        transactional_subscription.save()
    elif list == "marketing_outreach":
        create_klaviyo_profile(request.user.email, {
            "newsletter_general": True,
        })

    return HttpResponse()


def send_verification_email(user):
    token = default_token_generator.make_token(user)
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    verification_url = reverse('registration:verify', kwargs={'uidb64': uid, 'token': token})
    full_url = f"{settings.SITE_URL}{verification_url}"
    html_content = render_to_string("mail/verification.html", {"full_url": full_url})

    send_email(user.email, "Confirm your email address", html_content)

