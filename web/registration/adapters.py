from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from allauth.socialaccount.models import SocialAccount
from .models import LinkedinConnection, CustomUser
from django.urls import reverse


import logging
logger = logging.getLogger(__name__)


class TaprootSocialAccountAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        # Check for both old and new provider IDs
        if sociallogin.account.provider not in ["linkedin", "linkedin_openid_connect"]:
            return

        # Get email from social login
        email = sociallogin.user.email
        if not email:
            return
        
        # First check if there's already an allauth social account
        existing_social_account = SocialAccount.objects.filter(
            provider=sociallogin.account.provider,
            user__email=email
        ).first()
        
        if existing_social_account:
            # Account already connected through allauth, let the normal flow continue
            return
            
        # If no allauth connection, check legacy LinkedIn connection
        try:
            # First get the CustomUser by email
            existing_user = CustomUser.objects.filter(email=email).first()
            if existing_user:
                # Then look for LinkedIn connection using the user's ID
                linkedin_connection = LinkedinConnection.objects.filter(user_id=existing_user.id).first()
                if linkedin_connection:
                    sociallogin.connect(request, existing_user)
        except Exception as e:
            logger.error(f"Error connecting LinkedIn account: {e}")
            pass
