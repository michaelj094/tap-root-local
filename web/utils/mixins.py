from django.db import models
from favorites.models import Favorite
from django.contrib.contenttypes.models import ContentType

class SearchResultMixin(models.Model):
    class Meta:
        abstract = True

    def to_search_result(self, include_inquiry=False, user_favorite=None):
        description = self.get_description()
        short_description = description
        max_length = 180
        if len(description) > max_length:
            truncated = description[:max_length]
            words = truncated.split(' ')[:-1]
            short_description = ' '.join(words) + '...'

        inquiry_status = None
        if include_inquiry:
            if self._meta.model_name == 'project':
                inquiry_status = self.project_inquiries.filter(user_id=self.user_id).first().state
            elif self._meta.model_name == 'session':
                inquiry_status = self.session_inquiries.filter(user_id=self.user_id).first().state

        favorited = False
        if user_favorite:
            content_type = ContentType.objects.get_for_model(self._meta.model)
            favorited = Favorite.objects.filter(user=user_favorite, content_type=content_type, object_id=self.pk).exists()

        return {
            'id': self.pk,
            'type': self._meta.model_name,
            'name': self.get_name(),
            'title': self.get_description(),
            'description': self.get_description(),
            'short_description': short_description,
            'needs': self.get_needs(),
            'skills': self.get_skills(),
            'volunteer_skills': self.get_volunteer_skills(),
            'cause_root_name': self.organization.issue.name if self.organization and self.organization.issue else None,
            'skill': self.get_skill(),
            'organization_id': self.organization_id,
            'organization_website': self.organization.website if self.organization else "",
            'organization_mission': self.organization.mission if self.organization and self.organization.mission and not self.organization.mission.startswith('[') else "",
            'project_count': self.organization.projects_completed_count if self.organization else 0,
            'image_id': self.get_image_id(),
            'focus_area': self.organization.focus_area if self.organization and self.organization.focus_area else [],
            'needs_accomplish': self.needs_accomplish if hasattr(self, 'needs_accomplish') else "",
            'needs_support': self.needs_support if hasattr(self, 'needs_support') else "",
            'needs_value': self.needs_value if hasattr(self, 'needs_value') else "",
            'organization_name': self.get_organization_name(),
            'organization_member_since': self.organization.created_at if self.organization else None,
            'organization_bytescale_id': self.organization.bytescale_id if self.organization else None,
            'organization_location': f"{self.organization.location_city}, {self.organization.location_state}" if self.organization and self.organization.location_city and self.organization.location_state else "",
            'created_at': self.created_at,
            'category': self.get_category(),
            'image': self.get_image(),
            'inquiry_status': inquiry_status,
            'state': self.state,
            'favorited': favorited,
            'user_id': self.user_id
        }

    def get_name(self):
        raise NotImplementedError
    
    def get_organization_location(self):
        raise NotImplementedError
    
    def get_needs(self):
        raise NotImplementedError
    
    def get_skill(self):
        raise NotImplementedError
    
    def get_skills(self):
        raise NotImplementedError
    
    def get_volunteer_skills(self):
        return [skill.name for skill in self.volunteer_skills.all()]
    
    def get_image(self):
        categories = [
            "Animals",
            "Arts-Culture-Humanities",
            "Civil-Rights-Social-Justice",
            "Community-Development",
            "Disaster-Relief",
            "Disease-Medical-Research",
            "Diversity-Inclusion",
            "Education",
            "Environment",
            "Health-Nutrition",
            "Housing-Homelessness",
            "Human-Rights",
            "Hunger-Food-Insecurity",
            "International-Peace-Security",
            "Legal-Services",
            "LGBTQIA+",
            "Parks-Recreation",
            "Philanthropy-Capacity-Building",
            "Science-and-Technology",
            "Social-Services",
            "Veterans",
            "Women-Girls",
            "Workforce-Development",
            "Youth-Development"
        ]

        if self._meta.model_name == 'session':
            if self.project_category.parent:
                machine_name = self.project_category.parent.name.replace(" ", "-").replace("&", "").replace(",", "")
            else:
                machine_name = self.project_category.name.replace(" ", "-").replace("&", "").replace(",", "")

            machine_name = "Legal-Services"

            if machine_name in categories:
                return f"opportunity/badges/{machine_name}.png"
            else:
                return None
        else:
            return None
            
        return None

    def get_description(self):
        raise NotImplementedError

    def get_image_id(self):
        raise NotImplementedError

    def get_organization_name(self):
        raise NotImplementedError

    def get_category(self):
        raise NotImplementedError
