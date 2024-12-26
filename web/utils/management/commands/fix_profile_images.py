from django.core.management.base import BaseCommand
from attachment.models import ProfileImage
from user_profile.models import UserProfile


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        for profile_image in ProfileImage.objects.all():
            user_profile = UserProfile.objects.filter(
                id=profile_image.user_id,
                bytedance_profile_image_url=None
            ).first()

            if user_profile:
                try:
                    extension = profile_image.avatar_content_type.split("/")[1]
                except (IndexError, AttributeError):
                    self.stdout.write(self.style.WARNING(f'Invalid content type for profile image {profile_image.id}'))
                    continue

                cdn_url = f"/uploads/profile-images/{profile_image.id}-{profile_image.avatar_id}.{extension}"

                user_profile.bytedance_profile_image_url = cdn_url
                user_profile.save()

        self.stdout.write(self.style.SUCCESS('Successfully updated profile image URLs'))
