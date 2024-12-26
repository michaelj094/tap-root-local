from enum import Enum
from typing import Optional
from django.conf import settings
from django.contrib.contenttypes.fields import GenericRelation, GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.contrib.postgres.fields import ArrayField
from django.db import models
from favorites.models import Favorite
from organization.models import Organization
from utils.mixins import SearchResultMixin
from user_profile.models import ProfileCategory, ProfileCategoryType
from session.conference_lines import ConferenceLine, ConferenceLineRegistry


class VolunteerSkillCategory(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'volunteer_skill_categories'
        verbose_name_plural = 'volunteer skill categories'

    def __str__(self):
        return self.name


class VolunteerSkill(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(VolunteerSkillCategory, on_delete=models.CASCADE, related_name='skills')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        db_table = 'volunteer_skills'

    def __str__(self):
        return self.name


class ProjectCategory(models.Model):
    created_at = models.DateTimeField(blank=True, null=True, auto_now_add=True)
    updated_at = models.DateTimeField(blank=True, null=True, auto_now=True)
    group_slug = models.TextField()
    enabled = models.BooleanField()
    international = models.BooleanField()
    name = models.TextField()
    slug = models.TextField()
    hourly_rate = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = "project_categories"

    def __str__(self):
        return self.name


class ProjectState(Enum):
    DRAFT = 'draft'
    APPLIED = 'applied'
    REVIEWABLE = 'reviewable'
    PUBLISHED = 'published'
    DEACTIVATED = 'deactivated'
    REJECTED = 'rejected'
    MATCHED = 'matched'
    COMPLETED = 'completed'
    CLOSED = 'closed'
    ADMIN_CLOSE = 'admin_close'
    NPO_REVIEW_EDIT = 'npo_review_edit'
    ARCHIVED = 'archived'

class ProjectInquiryState(Enum):
    DRAFT = 'draft'
    APPLIED = 'applied'
    CONFIRMED = 'confirmed'
    ACCEPTED = 'accepted'
    COMPLETED = 'completed'
    REJECTED = 'rejected'
    CANCELLED = 'cancelled'
    FAILED = 'failed'
    NPO_RESCHEDULED = 'npo_rescheduled'
    PBC_RESCHEDULED = 'pbc_rescheduled'
    MISSED = 'missed'
    NPO_EXPIRED = 'npo_expired'
    PBC_EXPIRED = 'pbc_expired'
    ADMIN_CLOSE = 'admin_close'

class Project(SearchResultMixin, models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True, auto_now_add=True)
    updated_at = models.DateTimeField(blank=True, null=True, auto_now=True)
    state = models.CharField(
        max_length=20,
        choices=[(state.value, state.name.capitalize()) for state in ProjectState],
        default=ProjectState.DRAFT.value
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, blank=True, null=True)
    needs_accomplish = models.TextField(blank=True, null=True)
    needs_support = models.TextField(blank=True, null=True)
    needs_value = models.TextField(blank=True, null=True)
    campaign_id = models.IntegerField(blank=True, null=True)
    image_id = models.IntegerField(blank=True, null=True)
    project_inquiries_count = models.IntegerField(default=0)
    admin_id = models.IntegerField(blank=True, null=True)
    project_group = models.TextField(blank=True, null=True)
    project_category = models.ForeignKey(ProjectCategory, on_delete=models.SET_NULL, blank=True, null=True)
    local_only = models.BooleanField(default=False)
    success_story = models.TextField(blank=True, null=True)
    partner_organization_id = models.BigIntegerField(blank=True, null=True)
    match_job_id = models.TextField(blank=True, null=True)
    satisfaction_rating = models.IntegerField(blank=True, null=True)
    agreed_at_community = models.DateTimeField(blank=True, null=True)
    timeline = models.IntegerField(default=0)
    publish_externally = models.BooleanField(blank=True, null=True)
    enable_success_story = models.BooleanField(default=False)
    is_archived = models.BooleanField(blank=True, null=True)
    share_metadata = models.JSONField(blank=True, null=True)
    project_template_id = models.IntegerField(blank=True, null=True)
    location = models.CharField(blank=True, null=True)
    searchable = models.TextField(blank=True, null=True)  # This field type is a guess.
    is_visible = models.BooleanField(blank=True, null=True)
    # linkedin_id = models.CharField(blank=True, null=True)
    favorites = GenericRelation(Favorite)
    volunteer_skills = models.ManyToManyField(VolunteerSkill, related_name='projects', blank=True)

    class Meta:
        managed = True
        db_table = "projects"

    def get_name(self):
        return f"Project for {self.organization.name}" if self.organization else "Project"

    def get_description(self):
        return self.description or ""

    def to_elasticsearch_dict(self):
        short_description = self.description[:100] + '...' if self.description and len(self.description) > 100 else self.description

        cause = None
        if self.organization:
            if self.organization.issue:
                cause = self.organization.issue
                
            if cause and cause.parent:
                cause = cause.parent

        return {
            'id': self.pk,
            'type': self._meta.model_name,
            'name': self.get_name(),
            'title': self.get_description(),
            'description': self.get_description(),
            'short_description': short_description,
            'needs': self.get_needs(),
            'skill': self.get_skill(),
            'organization_id': self.organization_id if self.organization else None,
            'organization_website': self.organization.website if self.organization else "",
            'organization_mission': self.organization.mission if self.organization else "",
            'organization_member_since': self.organization.created_at if self.organization else None,
            'needs_accomplish': self.needs_accomplish,
            'needs_support': self.needs_support,
            'needs_value': self.needs_value,
            'project_count': self.organization.projects_completed_count if self.organization else 0,
            'image_id': self.get_image_id(),
            'organization_name': self.get_organization_name(),
            'organization_location': self.get_organization_location(),
            'created_at': self.created_at,
            'category': self.project_category.name if self.project_category else "",
            'cause_root_id': cause.id if cause else None,
            'cause_root_name': cause.name if cause else "",
            'cause_name': self.organization.issue.name if self.organization and self.organization.issue else "",
            'category_group_slug': self.project_category.group_slug if self.project_category else "",
            'category_slug': self.project_category.slug if self.project_category else "",
            'image': self.get_image(),
            'state': self.state,
            'is_business': self.organization.is_business if self.organization else False,
            'favorited_by': list(self.favorites.values_list('user_id', flat=True)),
            'organization_bytescale_id': self.organization.bytescale_id if self.organization else None
        }

    def get_skill(self):
        return self.project_category.name if self.project_category else ""
    
    def get_skills(self):
        t = []
        taggings = Tagging.objects.filter(context="skills", taggable_type="Project", taggable_id=self.id)
        for tagging in taggings:
            try:
                t.append(Tag.objects.get(id=tagging.tag_id).name)
            except Tag.DoesNotExist:
                pass
        return t

    def get_image_id(self):
        return self.image_id or 1
    
    def get_needs(self):
        return self.needs_accomplish or ""
    
    def get_organization_location(self):
        return f"{self.organization.location_city}, {self.organization.location_state}" if self.organization and self.organization.location_city and self.organization.location_state else ""

    def get_organization_name(self):
        return self.organization.name if self.organization else ""

    def get_category(self):
        return self.project_category.name if self.project_category else None


class ProjectImage(models.Model):
    organization_id = models.IntegerField(blank=True, null=True)
    file_id = models.TextField(unique=True, blank=True, null=True)
    file_filename = models.TextField(blank=True, null=True)
    file_size = models.IntegerField(blank=True, null=True)
    file_content_type = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True, auto_now_add=True)
    updated_at = models.DateTimeField(blank=True, null=True, auto_now=True)

    class Meta:
        managed = True
        db_table = "project_images"


class ProjectTemplate(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(blank=True, null=True)
    project_category_id = models.IntegerField(blank=True, null=True)
    needs_accomplish = models.TextField(blank=True, null=True)
    needs_support = models.TextField(blank=True, null=True)
    needs_value = models.TextField(blank=True, null=True)
    timeline = models.IntegerField(blank=True, null=True)
    is_archived = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    sponsor = models.CharField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'project_templates'

    def __str__(self):
        return self.title or "Untitled Project Template"


class ProjectInquiry(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, db_column="user_id")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, db_column="project_id")
    qualifications = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True, auto_now_add=True)
    updated_at = models.DateTimeField(blank=True, null=True, auto_now=True)
    state = models.CharField(
        max_length=20,
        choices=[(state.value, state.name.capitalize()) for state in ProjectInquiryState],
        default=ProjectInquiryState.APPLIED.value
    )
    time_slots = ArrayField(models.DateTimeField(), blank=True, default=list)
    scheduled_for = models.DateTimeField(blank=True, null=True)
    decision_deadline = models.DateTimeField(blank=True, null=True)
    conference_line_id = models.IntegerField(blank=True, null=True)
    hours = models.IntegerField(blank=True, null=True)
    pbc_rating = models.IntegerField(blank=True, null=True)
    npo_rating = models.IntegerField(blank=True, null=True)
    satisfaction_rating = models.IntegerField(blank=True, null=True)
    pbc_review = models.TextField(blank=True, null=True)
    archived = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = "project_inquiries"
        unique_together = (("user_id", "project_id"),)

    def __str__(self):
        return f"Project Inquiry {self.id}"
    
    @property
    def conference_line(self) -> Optional[ConferenceLine]:
        if self.conference_line_id:
            return ConferenceLineRegistry.find(self.conference_line_id)
        return None


class Tagging(models.Model):
    tag_id = models.IntegerField(blank=True, null=True)
    taggable_id = models.IntegerField(blank=True, null=True)
    taggable_type = models.CharField(max_length=255, blank=True, null=True)
    tagger_id = models.IntegerField(blank=True, null=True)
    tagger_type = models.CharField(max_length=255, blank=True, null=True)
    context = models.CharField(max_length=128, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'taggings'
        unique_together = (('tag_id', 'taggable_id', 'taggable_type', 'context', 'tagger_id', 'tagger_type'),)


class Tag(models.Model):
    name = models.CharField(unique=True, max_length=255, blank=True, null=True)
    taggings_count = models.IntegerField(blank=True, null=True)
    hidden = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'tags'