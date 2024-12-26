from enum import Enum
from typing import Optional

from django.conf import settings
from django.contrib.contenttypes.fields import GenericRelation
from django.contrib.postgres.fields import ArrayField
from django.db import models
from favorites.models import Favorite
from organization.models import Organization
from project.models import ProjectCategory
from user_profile.models import ProfileCategory
from utils.mixins import SearchResultMixin
from session.conference_lines import ConferenceLine, ConferenceLineRegistry
from project.models import Tag, Tagging, VolunteerSkill


class SessionState(Enum):
    DRAFT = 'draft'
    PENDING = 'pending'
    PUBLISHED = 'published'
    MATCHED = 'matched'
    COMPLETED = 'completed'
    CANCELLED = 'cancelled'
    EXPIRED = 'expired'
    CLOSED = 'closed'
    ADMIN_CLOSE = 'admin_close'

class SessionInquiryState(Enum):
    APPLIED = 'applied'
    MATCHED = 'matched'
    STARTED = 'started'
    COMPLETED = 'completed'
    REJECTED = 'rejected'
    CANCELLED = 'cancelled'
    NPO_RESCHEDULED = 'npo_rescheduled'
    PBC_RESCHEDULED = 'pbc_rescheduled'
    MISSED = 'missed'
    NPO_EXPIRED = 'npo_expired'
    PBC_EXPIRED = 'pbc_expired'
    ADMIN_CLOSED = 'admin_closed'
    DRAFT = 'draft'

class Session(SearchResultMixin, models.Model):
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)
    state = models.CharField(
        choices=[(state.value, state.name.capitalize()) for state in SessionState],
        default=SessionState.DRAFT.value
    )
    description = models.TextField(blank=True, null=True)
    consultant_id = models.IntegerField(blank=True, null=True)
    nonprofit_id = models.IntegerField(blank=True, null=True)
    scheduled_for = models.DateTimeField(blank=True, null=True)
    goal = models.TextField(blank=True, null=True)
    time_slots = ArrayField(models.DateTimeField(), blank=True, default=list)
    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, blank=True, null=True, db_column="organization_id")
    conference_line_id = models.IntegerField(blank=True, null=True)
    project_category = models.ForeignKey(ProjectCategory, on_delete=models.SET_NULL, blank=True, null=True, db_column="project_category_id")
    skills = models.ManyToManyField(ProfileCategory, related_name='session_skills')
    partner_organization_id = models.BigIntegerField(blank=True, null=True)
    archived = models.BooleanField(blank=True, null=True)
    is_business = models.BooleanField(blank=True, null=True)
    searchable = models.TextField(blank=True, null=True)  # This field type is a guess.
    interest = models.TextField(blank=True, null=True)
    advice_type = models.CharField(blank=True, null=True)
    session_inquiries_count = models.IntegerField(default=0)
    # linkedin_id = models.CharField(blank=True, null=True)
    favorites = GenericRelation(Favorite)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, models.SET_NULL, null=True, blank=True)
    volunteer_skills = models.ManyToManyField(VolunteerSkill, related_name='sessions', blank=True)

    class Meta:
        managed = True
        db_table = "sessions"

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
            'organization_id': self.organization_id,
            'organization_website': self.organization.website if self.organization else "",
            'organization_mission': self.organization.mission if self.organization else "",
            'organization_member_since': self.organization.created_at if self.organization else None,
            'project_count': self.organization.projects_completed_count if self.organization else 0,
            'image_id': self.get_image_id(),
            'organization_name': self.get_organization_name(),
            'organization_location': f"{self.organization.location_city}, {self.organization.location_state}" if self.organization and self.organization.location_city and self.organization.location_state else "",
            'created_at': self.created_at,
            'cause_root_id': cause.id if cause else None,
            'cause_root_name': cause.name if cause else "",
            'cause_name': self.organization.issue.name if self.organization and self.organization.issue else "",
            'category': self.project_category.name if self.project_category else "",
            'category_group_slug': self.project_category.group_slug if self.project_category else "",
            'category_slug': self.project_category.slug if self.project_category else "",
            'image': self.get_image(),
            'state': self.state,
            'is_business': self.organization.is_business if self.organization else False,
            'favorited_by': [str(favorite.user_id) for favorite in self.favorites.all()],
            'skills': self.get_skills(),
            'organization_bytescale_id': self.organization.bytescale_id if self.organization else None
        }

    def get_name(self):
        return "1-Hour Consultation"

    def get_description(self):
        return self.description or ""
    
    def get_skill(self):
        return self.project_category.name if self.project_category else ""
    
    def get_skills(self):
        t = []
        taggings = Tagging.objects.filter(context="skills", taggable_type="Session", taggable_id=self.id)
        for tagging in taggings:
            try:
                t.append(Tag.objects.get(id=tagging.tag_id).name)
            except Tag.DoesNotExist:
                pass
        return t

    def get_image_id(self):
        return 1
    
    def get_needs(self):
        return self.goal or ""

    def get_organization_name(self):
        return self.organization.name if self.organization else ""

    def get_category(self):
        return self.project_category.name if self.project_category else None

    def get_image(self):
        # Implement this method based on your image handling logic
        return None  # Placeholder


class SessionImage(models.Model):
    id = models.BigAutoField(primary_key=True)
    session_id = models.BigIntegerField(blank=True, null=True)
    image_id = models.CharField(blank=True, null=True)
    image_filename = models.CharField(blank=True, null=True)
    image_size = models.CharField(blank=True, null=True)
    image_content_type = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = True
        db_table = "session_images"


class SessionInquiry(models.Model):
    id = models.BigAutoField(primary_key=True)
    session = models.ForeignKey(Session, on_delete=models.DO_NOTHING)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.DO_NOTHING)
    interest = models.TextField(blank=True, null=True)
    time_slots = ArrayField(models.DateTimeField(), blank=True, default=list)
    state = models.CharField(
        choices=[(state.value, state.name.capitalize()) for state in SessionInquiryState],
        default=SessionInquiryState.DRAFT.value
    )
    scheduled_for = models.DateTimeField(blank=True, null=True)
    conference_line_id = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    decision_deadline = models.DateTimeField(blank=True, null=True)
    archived = models.BooleanField(blank=True, null=True)
    reason = models.CharField(blank=True, null=True)
    npo_note = models.CharField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = "session_inquiries"

    @property
    def conference_line(self) -> Optional[ConferenceLine]:
        if self.conference_line_id:
            return ConferenceLineRegistry.find(self.conference_line_id)
        return None
