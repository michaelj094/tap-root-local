from enum import Enum

from django.conf import settings
from django.db import models
from django.contrib.postgres.fields import ArrayField


class UserRole(Enum):
    VOLUNTEER = 1
    NON_PROFIT = 2
    SMALL_BUSINESS = 3

class UserProfile(models.Model):
    created = models.DateTimeField(blank=True, null=True, db_column="created_at", auto_now_add=True)
    updated = models.DateTimeField(blank=True, null=True, db_column="updated_at", auto_now=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="user_profile", null=True, blank=True) 
    linkedin_profile_url = models.TextField(blank=True, null=True)
    can_be_recommended_cached = models.BooleanField(default=False)
    inbound_source = models.TextField(blank=True, null=True)
    phone = models.TextField(blank=True, null=True)
    email = models.TextField(unique=True)
    email_confirmed_at = models.DateTimeField(blank=True, null=True)
    last_sign_in_time = models.DateTimeField(blank=True, null=True)
    last_sign_in_ip = models.TextField(blank=True, null=True)
    notification_settings = models.JSONField(blank=True, null=True)
    location = models.JSONField(blank=True, null=True)
    projects_completed_count = models.IntegerField(default=0)
    resume_url = models.TextField(blank=True, null=True)
    portfolio_url = models.TextField(blank=True, null=True)
    taproot_training = models.BooleanField(default=False)
    taproot_mvp = models.BooleanField(default=False)
    nonprofit = models.BooleanField(default=False)
    consultant = models.BooleanField(default=False)
    organization = models.ForeignKey("organization.Organization", blank=True, null=True, on_delete=models.SET_NULL)
    agreed_at_tos = models.DateTimeField(blank=True, null=True)
    geo = models.JSONField(blank=True, null=True)
    latitude = models.DecimalField(max_digits=65535, decimal_places=65535, blank=True, null=True)
    longitude = models.DecimalField(max_digits=65535, decimal_places=65535, blank=True, null=True)
    first_name = models.TextField(blank=True, null=True)
    last_name = models.TextField(blank=True, null=True)
    timezone_identifier = models.TextField(blank=True, null=True)
    location_country = models.TextField(blank=True, null=True)
    location_region = models.TextField(blank=True, null=True)
    location_city = models.TextField(blank=True, null=True)
    location_id = models.IntegerField(blank=True, null=True)
    location_ip = models.JSONField(blank=True, null=True)
    timezone_offset = models.IntegerField(default=0)
    created_by = models.TextField(blank=True, null=True)
    recommendation_day = models.IntegerField(blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    availability = models.JSONField(blank=True, null=True)
    office = models.TextField(blank=True, null=True)
    programs = models.JSONField(blank=True, null=True)
    redacted = models.BooleanField(blank=True, null=True)
    tracking_info = models.JSONField(blank=True, null=True)
    phone_country_code = models.TextField(blank=True, null=True)
    deactivated = models.BooleanField(blank=True, null=True)
    twitter_handle = models.CharField(blank=True, null=True)
    resume = models.TextField(blank=True, null=True)
    role = models.CharField(blank=True, null=True)
    user_role = models.IntegerField(choices=[(role.value, role.name) for role in UserRole], null=True, blank=True)
    share_metadata = models.JSONField(blank=True, null=True)
    facebook_profile_url = models.CharField(blank=True, null=True)
    first_time_user = models.BooleanField(blank=True, null=True)
    business = models.BooleanField(blank=True, null=True)
    skipped_confirmation = models.BooleanField(blank=True, null=True)
    profession = models.CharField(blank=True, null=True)
    partner_user = models.BooleanField(blank=True, null=True)
    issue_areas = ArrayField(models.CharField(max_length=255), blank=True, null=True, default=list)
    skipped_issue_area = models.BooleanField(blank=True, null=True)
    bytedance_profile_image_url = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = "users"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}" if self.first_name and self.last_name else self.user.email


class ProfileCategoryType(Enum):
    PROFESSIONAL_STRENGTH = 1
    CAUSE = 2


class ProfileCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    type = models.IntegerField(choices=[(type.value, type.name) for type in ProfileCategoryType], null=True, blank=True)
    parent = models.ForeignKey('self', null=True, blank=True, related_name='children', on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class UserStrength(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='user_profile_categories')
    category = models.ForeignKey(ProfileCategory, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ('user', 'category')
        

class UserCause(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='user_profile_causes')
    category = models.ForeignKey(ProfileCategory, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ('user', 'category')
