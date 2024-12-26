from django.contrib import admin
from django.urls import path
from django.http import HttpResponseRedirect, HttpResponse
from django.utils.html import format_html
from unfold.admin import ModelAdmin
from attachment.models import ActiveStorageAttachment, ActiveStorageBlob
from project.models import Project
from session.models import Session
from user_profile.models import UserProfile, UserRole
from django.contrib.auth import get_user_model
from utils.tasks import generate_csv_report

from . import models
@admin.action(description="Generate CSV report for filtered results")
def generate_filtered_report(modeladmin, request, queryset):
    if not queryset:
        modeladmin.message_user(request, "No items selected for report generation.", level="ERROR")
        return

    # Convert QuerySet to a list of IDs
    selected_ids = list(queryset.values_list('id', flat=True))
    
    # Create a dictionary with the list of IDs
    filter_kwargs = {'id__in': selected_ids}
    
    # Example report metadata
    report_name = "Filtered_Report"
    report_type = "organization"
    
    # Enqueue the Celery task
    generate_csv_report.delay(filter_kwargs, report_name, report_type)
    # generate_csv_report(filter_kwargs, report_name, report_type)

    modeladmin.message_user(request, f"Your filtered report has been queued for {queryset.count()} items.")

class ProjectInline(admin.TabularInline):
    model = Project
    fields = ('user', 'description', 'state', 'project_category', 'created_at')
    readonly_fields = ('user', 'description', 'state', 'project_category', 'created_at')
    can_delete = False
    max_num = 0
    extra = 0
    per_page = 10
    ordering = ('-created_at',)
    raw_id_fields = ('user',)
    show_change_link = True
    
    def has_add_permission(self, request, obj=None):
        return False
        
    def get_queryset(self, request):
        return (super().get_queryset(request)
                .select_related('user', 'project_category'))

class SessionInline(admin.TabularInline):
    model = Session
    fields = ('user', 'description', 'state', 'get_categories', 'created_at')
    readonly_fields = ('user', 'description', 'state', 'get_categories', 'created_at')
    can_delete = False
    per_page = 10
    max_num = 0
    extra = 0
    ordering = ('-created_at',)
    raw_id_fields = ('user',)
    show_change_link = True

    def get_queryset(self, request):
        return (
            Session.objects
            .select_related('user')
            .prefetch_related('volunteer_skills')
            .only(
                'id', 'created_at', 'description', 'state',
                'user__id', 'user__email',
            )
            .order_by('-created_at')
        )
    
    def get_categories(self, obj):
        return ", ".join(skill.name for skill in obj.volunteer_skills.all())
    get_categories.short_description = "Categories"
        
class AssociatedUsersInline(admin.TabularInline):
    model = UserProfile
    fields = ('user', 'full_name', 'email', 'user_role', 'created')
    readonly_fields = ('user', 'full_name', 'email', 'user_role', 'created')
    can_delete = False
    per_page = 10
    max_num = 0
    extra = 0
    ordering = ('-created',)
    raw_id_fields = ('user',)
    show_change_link = True
    
    def get_queryset(self, request):
        return (
            UserProfile.objects
            .select_related('user')
            .only(
                'id', 'created', 'user_role', 'first_name', 'last_name',
                'user__id', 'user__email',
            )
            .order_by('-created')
        )
    
    def full_name(self, obj):
        return obj.full_name
    full_name.short_description = "Name"
    
    def email(self, obj):
        return obj.user.email if obj.user else obj.email
    email.short_description = "Email"
    
    def user_role(self, obj):
        return UserRole(obj.user_role).name if obj.user_role else '-'
    user_role.short_description = "Role"

class OrganizationAdmin(ModelAdmin):
    list_per_page = 25
    list_display = ('id', 'name', 'state', 'approve_button')
    search_fields = ('id', 'name')
    list_filter = ('state',)
    inlines = [ProjectInline, SessionInline, AssociatedUsersInline]
    list_select_related = True
    list_per_page = 50
    raw_id_fields = ('user',)
    actions = [generate_filtered_report]
    def get_inline_instances(self, request, obj=None):
        # Only load inlines when viewing a single object
        if not obj:
            return []
        return super().get_inline_instances(request, obj)
    
    def approve_button(self, obj):
        if obj.state != models.OrganizationState.APPROVED.value:
            return format_html(
                '<a class="button" href="{}">Approve</a>',
                f'/admin/organization/organization/{obj.id}/approve/'
            )
        return "Already approved"
    
    approve_button.short_description = 'Approve'
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                '<id>/approve/',
                self.admin_site.admin_view(self.approve_view),
                name='organization-approve',
            ),
        ]
        return custom_urls + urls
    
    def approve_view(self, request, id):
        organization = self.get_object(request, id)
        organization.approve()
        return HttpResponseRedirect("../../")
    
    def get_queryset(self, request):
        return (
            super()
            .get_queryset(request)
        )

class PartnerOrganizationAdmin(ModelAdmin):
    list_display = ['name', 'slug', 'enabled', 'created_at', 'updated_at']
    list_filter = ['enabled', 'signing_enabled', 'premium']
    search_fields = ['name', 'slug', 'email_domain']
    readonly_fields = ['created_at', 'updated_at', 'display_logo', 'display_homepage_logo']
    change_form_template = 'admin/partner_organization_change_form.html'
    
    def display_logo(self, obj):
        attachment = ActiveStorageAttachment.objects.filter(
            record_type="PartnerOrganization",
            record_id=obj.id,
            name="logo"
        ).first()
        
        if attachment and (blob := ActiveStorageBlob.objects.filter(id=attachment.blob_id).first()):
            url = f"https://upcdn.io/FW25cG4/raw/uploads/partners/{attachment.name}-{blob.id}.{blob.filename.split('.')[-1]}"
            return format_html('<img src="{}" style="max-height: 100px; max-width: 300px;"/>', url)
        return "No logo uploaded"
    display_logo.short_description = 'Logo'
    
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                '<id>/upload-logo/',
                self.admin_site.admin_view(self.upload_logo_view),
                name='partner-organization-upload-logo',
            ),
            path(
                '<id>/upload-homepage-logo/',
                self.admin_site.admin_view(self.upload_homepage_logo_view),
                name='partner-organization-upload-homepage-logo',
            ),
        ]
        return custom_urls + urls
    
    def upload_logo_view(self, request, id):
        import json
        partner_organization = self.get_object(request, id)
        data = json.loads(request.body)
        partner_organization.bytescale_path = data.get('bytescale_path')
        partner_organization.save()
        return HttpResponse(status=200)

    def upload_homepage_logo_view(self, request, id):
        import json
        partner_organization = self.get_object(request, id)
        data = json.loads(request.body)
        partner_organization.homepage_bytescale_path = data.get('bytescale_path')
        partner_organization.save()
        return HttpResponse(status=200)
    
    def display_homepage_logo(self, obj):
        attachment = ActiveStorageAttachment.objects.filter(
            record_type="PartnerOrganization",
            record_id=obj.id,
            name="homepage_logo"
        ).first()
        
        if attachment and (blob := ActiveStorageBlob.objects.filter(id=attachment.blob_id).first()):
            url = f"https://upcdn.io/FW25cG4/raw/uploads/partners/{attachment.name}-{blob.id}.{blob.filename.split('.')[-1]}"
            return format_html('<img src="{}" style="max-height: 100px; max-width: 300px;"/>', url)
        return "No homepage logo uploaded"
    display_homepage_logo.short_description = 'Homepage Logo'

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'homepage_title', 'description', 'site_url', 'enabled')
        }),
        ('Logos (Legacy Site)', {
            'fields': ('display_logo', 'display_homepage_logo')
        }),
        ('SAML Configuration', {
            'fields': ('saml_certificate', 'saml_sign_in_uri', 'signing_enabled')
        }),
        ('Settings', {
            'fields': ('email_domain', 'disable_email_confirmation', 'us_only',
                      'premium', 'is_password_enabled', 'is_partner', 'partner_type')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
        ('Logos (New)', {
            'fields': ()
        }),
    )

admin.site.register(models.Organization, OrganizationAdmin)
admin.site.register(models.PartnerOrganization, PartnerOrganizationAdmin)
