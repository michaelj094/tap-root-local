from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from .models import CustomUser
from user_profile.models import UserRole
import uuid
from django.http import HttpResponse, HttpResponseRedirect
from project.models import ProjectState
from user_profile.models import UserProfile
from project.models import ProjectInquiry
from organization.models import Organization
from project.models import Project
from session.models import SessionState
from session.models import SessionInquiry, Session
from django.urls import path
from datetime import datetime
from rangefilter.filters import DateRangeFilterBuilder
from organization.models import PartnerOrganizationUser, PartnerOrganization
from django.db.models import Count
from django import forms
from django.contrib.admin.widgets import ForeignKeyRawIdWidget

class StyledForeignKeyRawIdWidget(ForeignKeyRawIdWidget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.attrs.update({
            'class': UserProfileInlineForm.TEXT_INPUT_CLASSES,
            'style': 'width: calc(100% - 110px); display: inline-block;'  # Leave room for the lookup icon
        })

import csv


class CustomUserChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('email',)

class ProjectInquiryInline(admin.TabularInline):
    model = ProjectInquiry
    fields = ('project', 'state', 'created_at', 'updated_at')
    readonly_fields = ('project', 'state', 'created_at', 'updated_at')
    max_num = 0
    extra = 0
    can_delete = False
    ordering = ('-created_at',)

    def get_max_num(self, request, obj=None, **kwargs):
        return 10

    def get_queryset(self, request):
        return super().get_queryset(request).order_by('-created_at')

class SessionInquiryInline(admin.TabularInline):
    model = SessionInquiry
    fields = ('session', 'state', 'created_at', 'updated_at')
    readonly_fields = ('session', 'state', 'created_at', 'updated_at')
    max_num = 0
    extra = 0
    can_delete = False
    ordering = ('-created_at',)

    def get_max_num(self, request, obj=None, **kwargs):
        return 10

    def get_queryset(self, request):
        return super().get_queryset(request).order_by('-created_at')

class OrganizationInline(admin.TabularInline):
    model = Organization
    fields = ('name', 'state', 'created_at', 'updated_at')
    readonly_fields = ('name', 'state', 'created_at', 'updated_at')
    max_num = 0
    extra = 0
    can_delete = False
    ordering = ('-created_at',)

    def get_queryset(self, request):
        return super().get_queryset(request).order_by('-created_at')

class UserProfileInlineForm(forms.ModelForm):
    # Common text input styling for django-unfold
    TEXT_INPUT_CLASSES = (
        "border bg-white font-medium min-w-20 rounded-md shadow-sm text-font-default-light "
        "text-sm focus:ring focus:ring-primary-300 focus:border-primary-600 focus:outline-none "
        "group-[.errors]:border-red-600 group-[.errors]:focus:ring-red-200 dark:bg-gray-900 "
        "dark:border-gray-700 dark:text-font-default-dark dark:focus:border-primary-600 "
        "dark:focus:ring-primary-700 dark:focus:ring-opacity-50 dark:group-[.errors]:border-red-500 "
        "dark:group-[.errors]:focus:ring-red-600/40 px-3 py-2 w-full max-w-2xl"
    )
    
    TEXT_AREA_CLASSES = (
        "vLargeTextField border bg-white font-medium min-w-20 rounded-md shadow-sm text-font-default-light "
        "text-sm focus:ring focus:ring-primary-300 focus:border-primary-600 focus:outline-none "
        "group-[.errors]:border-red-600 group-[.errors]:focus:ring-red-200 dark:bg-gray-900 "
        "dark:border-gray-700 dark:text-font-default-dark dark:focus:border-primary-600 "
        "dark:focus:ring-primary-700 dark:focus:ring-opacity-50 dark:group-[.errors]:border-red-500 "
        "dark:group-[.errors]:focus:ring-red-600/40 px-3 py-2 w-full max-w-4xl appearance-none expandable transition transition-height duration-75 ease-in-out"
    )

    # Text areas
    bio = forms.CharField(widget=forms.Textarea(attrs={'rows': 3, 'class': TEXT_AREA_CLASSES}), required=False)
    resume = forms.CharField(widget=forms.Textarea(attrs={'rows': 3, 'class': TEXT_AREA_CLASSES}), required=False)
    
    # Text inputs with styling
    inbound_source = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)
    first_name = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)
    last_name = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)
    location_country = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)
    location_region = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)
    location_city = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)
    linkedin_profile_url = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)
    portfolio_url = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)
    phone = forms.CharField(widget=forms.TextInput(attrs={'class': TEXT_INPUT_CLASSES}), required=False)

    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileInline(admin.StackedInline):
    model = UserProfile
    form = UserProfileInlineForm
    fields = ('inbound_source', 'first_name', 'last_name', 'location_country', 
              'location_region', 'location_city', 'resume', 'bio', 'portfolio_url', 'phone', 'linkedin_profile_url',
              'created', 'last_sign_in_time', 'organization')
    raw_id_fields = ('organization',)
    readonly_fields = ('created', 'last_sign_in_time')
    max_num = 1
    min_num = 0
    can_delete = False
    show_change_link = True
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'organization':
            kwargs['widget'] = StyledForeignKeyRawIdWidget(
                db_field.remote_field,
                self.admin_site,
            )
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

class CustomUserAdmin(UserAdmin):
    readonly_fields = ('partner_organization_info',)
    list_per_page = 25
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm
    model = CustomUser
    list_display = ('email', 'first_name', 'last_name', 'get_user_role', 'is_staff', 'is_active',)
    list_filter = ('user_profile__user_role', 'email_verified', 'is_staff', 'is_active', (
            "user_profile__last_sign_in_time",
            DateRangeFilterBuilder(
                title="Last Login",
                default_start=datetime(2020, 1, 1),
                default_end=datetime(2030, 1, 1),
            ),
        ),)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'partner_organization_info')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )
    search_fields = ('email',)
    ordering = ('email',)
    actions = ['close_accounts', 'export_as_csv']
    change_form_template = 'admin/custom_user_change_form.html'
    
    def partner_organization_info(self, obj):
        partner_user = PartnerOrganizationUser.objects.filter(user_id=obj.id).first()
        if partner_user:
            partner_organization = PartnerOrganization.objects.filter(id=partner_user.partner_organization_id).first()
            
            if partner_organization:
                return f"{partner_organization.name} (Admin: {partner_user.admin}, Master Admin: {partner_user.master_admin}, Employee: {partner_user.is_employee})"
        return '-'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('export-csv/', self.export_filtered_csv, name='export-users-csv'),
            path('<path:object_id>/close-account/', 
                 self.admin_site.admin_view(self.close_single_account), 
                 name='customuser_close_account'),
            path('<path:object_id>/resend-verification/', 
                 self.admin_site.admin_view(self.resend_verification_email), 
                 name='customuser_resend_verification'),
        ]
        return custom_urls + urls

    def export_filtered_csv(self, request):
        # Get queryset from changelist
        cl = self.get_changelist_instance(request)
        queryset = cl.get_queryset(request)
        
        # Use existing export_as_csv logic with filtered queryset
        return self.export_as_csv(request, queryset)

    def export_as_csv(self, request, queryset):
        meta = self.model._meta
        field_names = [
            'id', 'first_name', 'last_name', 'partner', 'project_inquiries_count',
            'session_inquiries_count', 'skills', 'created_at', 'inbound_source',
            'nonprofit', 'consultant', 'business', 'location_country', 'location_region',
            'location_city', 'email', 'email_confirmed_at', 'organization',
            'organization_name', 'org_approval_status', 
            'last_sign_in_time', 'projects_published', 'sessions_published',
            'project_count', 'session_inquiries_completed', 'issue_areas',
            'gender_identity', 'race_ethnicity', 'age', 'membership_affiliation'
        ]
        
        # Prefetch related data to avoid N+1 queries
        queryset = queryset.prefetch_related(
            'user_profile',
            'organization',
        ).annotate(
            project_inquiries_count=Count('projectinquiry'),
            session_inquiries_count=Count('sessioninquiry')
        )
        
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename={meta.verbose_name_plural}.csv'
        
        writer = csv.writer(response)
        writer.writerow(field_names)
        
        # Batch process organizations to get counts
        org_ids = [obj.organization.first().id for obj in queryset if hasattr(obj, 'organization') and obj.organization.first()]
        org_project_counts = {
            org_id: count for org_id, count in 
            Project.objects.filter(
                organization_id__in=org_ids, 
                state=ProjectState.PUBLISHED.value
            ).values('organization_id').annotate(
                count=Count('id')
            ).values_list('organization_id', 'count')
        }
        org_session_counts = {
            org_id: count for org_id, count in 
            Session.objects.filter(
                organization_id__in=org_ids, 
                state=SessionState.PUBLISHED.value
            ).values('organization_id').annotate(
                count=Count('id')
            ).values_list('organization_id', 'count')
        }
        
        for obj in queryset:
            profile = obj.user_profile if hasattr(obj, 'user_profile') else None
            org = obj.organization.first() if hasattr(obj, 'organization') else None
            org_id = org.id if org else None
            
            membership_affiliation = None
            partner_user = PartnerOrganizationUser.objects.filter(user_id=obj.id).first()
            if partner_user:
                partner_org = PartnerOrganization.objects.filter(id=partner_user.partner_organization_id).first()
                membership_affiliation = partner_org.name if partner_org else None
            
            row_data = [
                obj.id,
                profile.first_name if profile else '',
                profile.last_name if profile else '',
                'Yes' if profile and profile.partner_user else 'No',
                obj.project_inquiries_count,  # Using annotated field
                obj.session_inquiries_count,  # Using annotated field
                ', '.join(profile.skills) if profile and hasattr(profile, 'skills') else '',
                profile.created.strftime('%Y-%m-%d %H:%M:%S') if profile and profile.created else '',
                profile.inbound_source if profile else '',
                'Yes' if profile and profile.nonprofit else 'No',
                'Yes' if profile and profile.consultant else 'No',
                'Yes' if profile and profile.business else 'No',
                profile.location_country if profile else '',
                profile.location_region if profile else '',
                profile.location_city if profile else '',
                obj.email,
                profile.email_confirmed_at.strftime('%Y-%m-%d %H:%M:%S') if profile and profile.email_confirmed_at else '',
                'Yes' if org else 'No',
                org.name if org else '',
                org.state if org else '',
                # 'Yes' if profile and profile.notification_settings.get('marketing_outreach') else 'No',
                profile.last_sign_in_time.strftime('%Y-%m-%d %H:%M:%S') if profile and profile.last_sign_in_time else '',
                org_project_counts.get(org_id, 0),  # Using prefetched counts
                org_session_counts.get(org_id, 0),  # Using prefetched counts
                org_project_counts.get(org_id, 0),  # Using prefetched counts
                org_session_counts.get(org_id, 0),  # Using prefetched counts
                ', '.join(profile.issue_areas) if profile and profile.issue_areas else '',
                profile.gender_identity if profile and hasattr(profile, 'gender_identity') else '',
                profile.race_ethnicity if profile and hasattr(profile, 'race_ethnicity') else '',
                profile.age if profile and hasattr(profile, 'age') else '',
                membership_affiliation if membership_affiliation else ''
            ]
            writer.writerow(row_data)
            
        return response
    export_as_csv.short_description = "Export selected users as CSV"
    
    def delete_queryset(self, request, queryset):
        for obj in queryset:
            self._soft_delete_user(obj)
    
    def delete_model(self, request, obj):
        # Override delete_model to perform soft delete instead
        self._soft_delete_user(obj)
    
    def _soft_delete_user(self, user):
        # Helper method to consolidate soft delete logic
        random_suffix = uuid.uuid4().hex[:8]
        redacted_email = f"deleted-user-{random_suffix}@redacted.com"
        
        user.email = redacted_email
        user.is_active = False
        user.email_verified = False
        
        if hasattr(user, 'user_profile'):
            profile = user.user_profile
            profile.first_name = "Deleted"
            profile.last_name = "User"
            profile.save()
        
        user.save()

    def close_accounts(self, request, queryset):
        for user in queryset:
            user.close_account()
        self.message_user(request, f"Successfully closed {queryset.count()} accounts.")
    close_accounts.short_description = "Close selected accounts"

    def get_user_role(self, obj):
        if hasattr(obj, 'user_profile') and obj.user_profile and obj.user_profile.user_role:
            return UserRole(obj.user_profile.user_role).name
        return '-'
    get_user_role.short_description = 'User Role'
    
    def first_name(self, obj):
        if hasattr(obj, 'user_profile') and obj.user_profile and obj.user_profile.first_name:
            return str(obj.user_profile.first_name)
        return '-'
    first_name.short_description = 'First Name'
    
    def last_name(self, obj):
        if hasattr(obj, 'user_profile') and obj.user_profile and obj.user_profile.last_name:
            return str(obj.user_profile.last_name)
        return '-'
    last_name.short_description = 'Last Name'

    def get_inlines(self, request, obj=None):
        if not obj or not hasattr(obj, 'user_profile') or not obj.user_profile:
            return [UserProfileInline]
            
        user_role = obj.user_profile.user_role
        if user_role == UserRole.VOLUNTEER.value:
            return [UserProfileInline, ProjectInquiryInline, SessionInquiryInline]
        elif user_role in [UserRole.NON_PROFIT.value, UserRole.SMALL_BUSINESS.value]:
            return [UserProfileInline, OrganizationInline]
        return [UserProfileInline]

    def close_single_account(self, request, object_id):
        user = self.get_object(request, object_id)
        if user:
            user.close_account()
            self.message_user(request, "Successfully closed account.")
        return HttpResponseRedirect("../")

    def resend_verification_email(self, request, object_id):
        user = self.get_object(request, object_id)
        if user:
            from mail.views import send_verification_email
            send_verification_email(user)
            self.message_user(request, "Verification email sent successfully.")
        return HttpResponseRedirect("../")

admin.site.register(CustomUser, CustomUserAdmin)
