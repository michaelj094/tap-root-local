from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render
from django.urls import reverse
from user_profile.models import UserRole
from mail.views import send_verification_email
from .forms import SignupForm
from django.utils.http import urlsafe_base64_decode
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth import get_user_model
from organization.models import PartnerOrganizationUser
from django.conf import settings
from datetime import datetime
from ipware import get_client_ip
from registration.models import get_allowed_countries

import requests
import logging

logger = logging.getLogger(__name__)

User = get_user_model()


def partner_login(request):
    if not request.partner or not request.partner.saml_sign_in_uri:
        return redirect('marketing:index')
        
    return redirect('registration:initiate', partner_slug=request.partner.slug)

def role_selection(request):
    return render(request, "registration/role_selection.html", {})

@login_required
def welcome(request):
    if not request.user.email_verified:
        return redirect(reverse("registration:verify"))
    
    if not request.user.user_profile:
        return redirect(reverse("user_profile:welcome"))

    if request.user.user_profile.user_role in [UserRole.NON_PROFIT.value, UserRole.VOLUNTEER.value, UserRole.SMALL_BUSINESS.value]:
        return HttpResponseRedirect(reverse('dashboard:index'))
    else:
        return HttpResponseRedirect(reverse('marketing:index'))


@login_required
def resend_verification(request):
    send_verification_email(request.user)
    messages.success(request, "Verification email sent.")
    return redirect(reverse("registration:verify"))


# TODO: This is a temporary view to automatically verify users and redirect them to the appropriate onboarding page.
@login_required
def auto_verify(request):
    user = request.user

    user.email_verified = True
    user.save()
    
    if user.user_profile.user_role == UserRole.NON_PROFIT.value:
        return redirect(reverse("onboarding:nonprofit_register"))
    elif user.user_profile.user_role == UserRole.SMALL_BUSINESS.value:
        return redirect(reverse("onboarding:business_edit_organization"))
    else:
        return redirect(reverse("onboarding:volunteer_welcome"))


@login_required
def verify(request, uidb64=None, token=None):
    if uidb64 is None or token is None:
        return render(request, "registration/verify.html")
    
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        # TODO use is_active instead of email_verified?
        user.email_verified = True
        user.save()

        if user.user_profile.user_role == UserRole.NON_PROFIT.value:
            return redirect(reverse("onboarding:nonprofit_register"))
        elif user.user_profile.user_role == UserRole.SMALL_BUSINESS.value:
            return redirect(reverse("onboarding:business_edit_organization"))
        else:
            return redirect(reverse("onboarding:volunteer_welcome"))
    else:
        messages.error(request, "Invalid verification link.")
        return render(request, "registration/verify.html")


# Create your views here.
def signup(request, role=None):
    if request.user.is_authenticated:
        return redirect(reverse("dashboard:index"))
        
    if hasattr(request, 'partner') and request.partner:
        client_ip, _ = get_client_ip(request)
        if client_ip:
            try:
                response = requests.get(f'http://ip-api.com/json/{client_ip}')
                if response.status_code == 200:
                    data = response.json()
                    if data.get('status') == 'success':
                        country_code = data.get('countryCode')
                        allowed_countries = get_allowed_countries(request.partner.settings)
                        
                        if country_code not in allowed_countries:
                            messages.error(request, "Registration is not available in your country.")
                            return redirect('marketing:index')
                    else:
                        logger.error(f"IP lookup failed with status: {data.get('status')}")
                else:
                    logger.error(f"IP lookup failed with status code: {response.status_code}")
            except Exception as e:
                logger.error(f"Error checking country restrictions: {str(e)}")


    if request.method == "POST":
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()

            user.user_profile.first_name = form.cleaned_data.get("first_name")
            user.user_profile.last_name = form.cleaned_data.get("last_name")

            if role == "nonprofit":
                user.user_profile.user_role = UserRole.NON_PROFIT.value
            elif role == "volunteer":
                user.user_profile.user_role = UserRole.VOLUNTEER.value
            elif role == "small_business":
                user.user_profile.user_role = UserRole.SMALL_BUSINESS.value

            user.user_profile.save()

            # If there's a partner in the request, create PartnerOrganizationUser
            if hasattr(request, 'partner') and request.partner:
                try:
                    PartnerOrganizationUser.objects.create(
                        created_at=datetime.now(),
                        updated_at=datetime.now(),
                        user_id=user.id,
                        partner_organization_id=request.partner.id,
                        approved=True,
                        admin=False,
                        is_employee=True,
                    )
                except Exception as e:
                    logger.error(f"Error linking to partner organization: {e}")
            
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')

            messages.success(request, "Your account has been created.")

            send_verification_email(user)

            if user.user_profile.user_role == UserRole.NON_PROFIT.value:
                return redirect(reverse("registration:verify"))
            else:
                return redirect(reverse("registration:verify"))
    else:
        form = SignupForm()

    context = {"form": form, "role": role}

    return render(request, "registration/signup.html", context)

