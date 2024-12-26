from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from allauth.account.signals import user_signed_up
from django.dispatch import receiver
from utils.mixpanel import identify_user
from .models import UserRole, UserProfile

User = get_user_model()

@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        user_profile = UserProfile.objects.create(
            user=instance,
            email=instance.email
        )

        try:
            identify_user(instance, {
                'user_role': UserRole(user_profile.user_role).name if user_profile.user_role else None,
            })
        except Exception as e:
            print(f"Error identifying user in Mixpanel: {e}")
    else:
        if hasattr(instance, 'user_profile'):
            instance.user_profile.save()

@receiver(user_signed_up)
def create_user_profile_on_signup(sender, user, **kwargs):
    sociallogin = kwargs.get('sociallogin')
    if sociallogin:
        extra_data = sociallogin.account.extra_data
        first_name = extra_data.get('given_name') or extra_data.get('first_name')
        last_name = extra_data.get('surname') or extra_data.get('last_name')

        user_profile, created = UserProfile.objects.get_or_create(user=user)
        
        if first_name:
            user_profile.first_name = first_name
        if last_name:
            user_profile.last_name = last_name
            
        user_profile.can_be_recommended_cached = False
        user_profile.save()

        try:
            identify_user(user, {
                'is_social_signup': True,
                'user_role': user_profile.user_role,
            })
        except Exception as e:
            print(f"Error identifying user in Mixpanel: {e}")
