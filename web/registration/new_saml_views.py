from django.shortcuts import redirect
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import get_user_model
from allauth.account.utils import perform_login
from onelogin.saml2.auth import OneLogin_Saml2_Auth
from django.http import HttpResponse
from organization.models import PartnerOrganizationUser
from user_profile.models import UserRole

from .saml import build_saml_settings

import logging

logger = logging.getLogger(__name__)

User = get_user_model()

def init_saml_auth(request):
    # Here we assume request.partner is set by the middleware
    # If no partner is found, handle it accordingly (e.g. show error)
    partner = request.partner
    if not partner:
        # Handle error: no partner or SAML not enabled
        messages.error(request, "Partner SAML configuration not found or disabled.")
        return None

    req = {
        "https": "on" if request.is_secure() else "off",
        "http_host": request.get_host(),
        "script_name": request.path,
        # "server_port": request.META["SERVER_PORT"],
        "get_data": request.GET.copy(),
        "post_data": request.POST.copy()
    }
    settings = build_saml_settings(partner, request)
    logger.error(f"SAML: Settings: {settings}")
    return OneLogin_Saml2_Auth(req, settings)

def saml_metadata(request):
    partner = request.partner
    if not partner:
        return HttpResponse("No partner or SAML disabled", status=404)

    saml_settings = build_saml_settings(partner, request)
    metadata = saml_settings.get_sp_metadata()
    errors = saml_settings.validate_metadata(metadata)
    if errors:
        return HttpResponse("Error in metadata: %s" % (", ".join(errors)), status=500)
    return HttpResponse(content=metadata, content_type='text/xml')

def saml_login(request):
    auth = init_saml_auth(request)
    logger.error(f"SAML: Init auth: {auth}")
    if not auth:
        logger.error("SAML: No auth")
        return redirect('/')
    logger.error(f"SAML: redirecting to auth.login")
    return redirect(auth.login())

@csrf_exempt
def saml_acs(request):
    auth = init_saml_auth(request)
    if not auth:
        return redirect('/')
        
    auth.process_response()
    errors = auth.get_errors()
    if errors:
        # Add more detailed error logging
        logger.error(f"SAML: Invalid response from single sign-on provider: {errors}")
        logger.error(f"SAML: Last error reason: {auth.get_last_error_reason()}")
        # Log the raw response for debugging
        if 'SAMLResponse' in request.POST:
            logger.debug(f"SAML: Raw response: {request.POST['SAMLResponse']}")
        
        messages.error(request, "Invalid response from single sign-on provider.")
        return redirect('/')

    if auth.is_authenticated():
        # Add successful authentication logging
        logger.error("SAML: Authentication successful")
        attributes = auth.get_attributes()
        logger.error(f"SAML: Received attributes: {attributes}")
        
        user_email_val = extract_saml_attribute(attributes, 
            ['email', 'Email', 'http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress'])
        # first_name = extract_saml_attribute(attributes, 
        #     ['firstname', 'FirstName', 'http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name'])
        # last_name = extract_saml_attribute(attributes, 
        #     ['lastname', 'LastName', 'http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name'])

        if user_email_val:
            user_email_val = user_email_val.lower()

        # Try to find existing user or create a new one
        user = None
        if User.objects.filter(email=user_email_val).exists():
            user = User.objects.get(email=user_email_val)
            logger.error(f"SAML: Found user {user.email}")
            # Update user if needed, e.g.:
            # user.first_name = first_name or user.first_name
            # user.last_name = last_name or user.last_name
            # user.save()
        else:
            logger.error(f"SAML: Creating user {user_email_val}")
            # Create a new user
            user = User.objects.create(
                email=user_email_val,
                email_verified=True,
                is_active=True,
            )
            user.set_unusable_password()
            user.save()
            
            user.user_profile.user_role = UserRole.VOLUNTEER.value
            user.user_profile.save()

        # If you need to link user to partner, do it here:
        try:
            PartnerOrganizationUser.objects.get_or_create(
                partner_organization_id=request.partner.id, user_id=user.id, defaults={"uid": user_email_val, "is_employee": True}
            )
        except Exception as e:
            logger.error(f"SAML: Error creating PartnerOrganizationUser: {e}")
        
        logger.error(f"SAML: User: {user}")
        logger.error(f"SAML: User email: {user_email_val}")

        return perform_login(request, user, email_verification='optional')
    else:
        logger.error("SAML: Authentication failed or user not found")
        messages.error(request, "SAML authentication failed or user not found.")
        return redirect('/')

def extract_saml_attribute(attributes, keys):
    if not attributes:
        logger.error(f"SAML: Attributes dictionary is empty or None")
        return None
        
    logger.error(f"SAML: Searching for keys {keys} in attributes")
    logger.error(f"SAML: Available attribute keys: {list(attributes.keys())}")
    
    for k in keys:
        logger.error(f"SAML: Checking key: {k}")
        vals = attributes.get(k, None)
        logger.error(f"SAML: Value for key {k}: {vals}")
        if vals and len(vals) > 0:
            logger.error(f"SAML: Found value: {vals[0]}")
            return vals[0]
        else:
            logger.error(f"SAML: No valid value found for key {k}")
    
    logger.error(f"SAML: No matching attribute found for any of the keys: {keys}")
    return None
