from django.contrib import admin
from unfold.admin import ModelAdmin
from django.utils.html import format_html

from . import models

@admin.register(models.UserProfile)
class UserProfileAdmin(ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'email',
        'user_role_display',
        'location_display',
        'linkedin_link',
        'created',
        'last_sign_in_time',
    )
    readonly_fields = ('user',)
    raw_id_fields = ('user','organization')
    list_filter = ('user_role', 'location_country', 'created', 'last_sign_in_time')
    search_fields = ('first_name', 'last_name', 'email', 'location_city', 'location_country')
    readonly_fields = ('created', 'updated', 'last_sign_in_time')
    list_per_page = 25
    ordering = ('-created',)

    def full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}" if obj.first_name and obj.last_name else obj.email
    full_name.short_description = "Name"

    def user_role_display(self, obj):
        return models.UserRole(obj.user_role).name if obj.user_role else '-'
    user_role_display.short_description = "Role"

    def location_display(self, obj):
        if obj.location_city and obj.location_country:
            return f"{obj.location_city}, {obj.location_country}"
        return obj.location_country or '-'
    location_display.short_description = "Location"

    def linkedin_link(self, obj):
        if obj.linkedin_profile_url:
            return format_html('<a href="{}" target="_blank">LinkedIn</a>', obj.linkedin_profile_url)
        return '-'
    linkedin_link.short_description = "LinkedIn"

admin.site.register(models.UserStrength, ModelAdmin)
admin.site.register(models.UserCause, ModelAdmin)
