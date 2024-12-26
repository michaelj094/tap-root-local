from django.core.management.base import BaseCommand
from user_profile.models import ProfileCategory, ProfileCategoryType, UserCause
from user_profile.models import UserProfile
from organization.models import Organization
from django.db import transaction


class Command(BaseCommand):
    help = "Migrates legacy Rails skills to new Django skills"

    def handle(self, *args, **options):
        category_cache = {}
        
        with transaction.atomic():
            user_causes_to_create = []
            for user_profile in UserProfile.objects.all():
                if user_profile.issue_areas:
                    for issue_area in user_profile.issue_areas:
                        if issue_area not in category_cache:
                            try:
                                category_cache[issue_area] = ProfileCategory.objects.get(
                                    name=issue_area, 
                                    type=ProfileCategoryType.CAUSE.value
                                )
                            except ProfileCategory.DoesNotExist:
                                print(f"No cause found for {issue_area}")
                                continue
                        
                        cause = category_cache.get(issue_area)
                        if cause:
                            user_causes_to_create.append(UserCause(user=user_profile.user, category=cause))
            
            # Bulk create UserCause objects
            UserCause.objects.bulk_create(user_causes_to_create)

        for organization in Organization.objects.filter(issue__isnull=True, issue_area__isnull=False):
            if organization.issue_area:
                try:
                    issue_area = organization.issue_area
                    if issue_area == "Arts & Culture":
                        issue_area = "Arts, Culture, & Humanities"
                    elif issue_area == "Women's Rights":
                        issue_area = "Women & Girls"
                    elif issue_area == "Health/Wellness/Fitness":
                        issue_area = "Health & Nutrition"
                    elif issue_area == "Civil Rights":
                        issue_area = "Civil Rights & Social Justice"
                    elif issue_area == "Computer Services/Information Technology":
                        issue_area = "Science & Technology"

                    profile_category = ProfileCategory.objects.get(name=issue_area, type=ProfileCategoryType.CAUSE.value)
                    organization.issue = profile_category
                    organization.save()
                except ProfileCategory.DoesNotExist:
                    print(f"No cause found for {organization.issue_area}")
                    continue