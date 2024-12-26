from django.contrib import admin
from unfold.admin import ModelAdmin
from django import forms

from . import models
from .models import SessionState
from .models import SessionInquiryState
from project.models import VolunteerSkill
from utils.tasks import generate_csv_report


@admin.action(description="Generate CSV report for filtered results")
def generate_session_inquiry_report(modeladmin, request, queryset):
    if not queryset:
        modeladmin.message_user(request, "No items selected for report generation.", level="ERROR")
        return

    # Convert QuerySet to a list of IDs
    selected_ids = list(queryset.values_list('id', flat=True))
    
    # Create a dictionary with the list of IDs
    filter_kwargs = {'id__in': selected_ids}
    
    # Example report metadata
    report_name = "Filtered_Report"
    report_type = "session_inquiry"

    # Enqueue the Celery task
    generate_csv_report.delay(filter_kwargs, report_name, report_type)

    modeladmin.message_user(request, f"Your filtered report has been queued for {queryset.count()} items.")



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
    report_type = "session"  # Changed from "project" to "session"

    # Enqueue the Celery task
    generate_csv_report.delay(filter_kwargs, report_name, report_type)

    modeladmin.message_user(request, f"Your filtered report has been queued for {queryset.count()} items.")


class SessionAdmin(ModelAdmin):
    def get_volunteer_skills_display(self, obj):
        return ", ".join([skill.name for skill in obj.volunteer_skills.all()])
    
    get_volunteer_skills_display.short_description = 'Volunteer Skills'

    list_per_page = 25
    list_display = ('id', 'organization_id', 'user', 'state', 'created_at', 'get_skills_display', 'get_volunteer_skills_display')
    exclude = ('searchable', 'is_business', 'archived', 'time_slots', 'nonprofit_id', 'consultant_id')
    list_filter = ('state',)
    search_fields = ('id',)
    raw_id_fields = ('user', 'organization')
    actions = ['publish_sessions', generate_filtered_report]

    def publish_sessions(self, request, queryset):
        updated = 0
        for session in queryset:
            if session.state != SessionState.PUBLISHED.value:
                session.state = SessionState.PUBLISHED.value
                session.save()
                updated += 1
        
        if updated == 0:
            self.message_user(request, "Selected sessions were already published")
        else:
            self.message_user(request, f"Successfully published {updated} sessions")
    publish_sessions.short_description = "Publish selected sessions"
    
    def get_skills_display(self, obj):
        return ", ".join(obj.get_skills())

    get_skills_display.short_description = 'Skills'

    def get_form(self, request, obj=None, **kwargs):
        kwargs['fields'] = [
            f.name for f in self.model._meta.fields 
            if not f.auto_created and f.name not in ['created_at', 'updated_at']
        ] + ['volunteer_skills']
        form = super().get_form(request, obj, **kwargs)
        
        # Add advice_type choices
        form.base_fields['advice_type'] = forms.ChoiceField(
            choices=[
                ('', '---------'),  # Empty choice
                ('brainstorming', 'Brainstorming'),
                ('project_planning', 'Project Planning'),
                ('problem_solving', 'Problem Solving'),
                ('training', 'Training'),
                ('other', 'Other')
            ],
            required=False,
            widget=forms.Select(attrs={'class': 'border bg-white font-medium min-w-20 rounded-md shadow-sm text-font-default-light text-sm focus:ring focus:ring-primary-300 focus:border-primary-600 focus:outline-none group-[.errors]:border-red-600 group-[.errors]:focus:ring-red-200 dark:bg-gray-900 dark:border-gray-700 dark:text-font-default-dark dark:focus:border-primary-600 dark:focus:ring-primary-700 dark:focus:ring-opacity-50 dark:group-[.errors]:border-red-500 dark:group-[.errors]:focus:ring-red-600/40 px-3 py-2 w-full pr-8 max-w-2xl appearance-none'}),
            initial=obj.advice_type if obj else ''
        )

        # Get all tags that have been used as skills
        taggings = models.Tagging.objects.filter(
            context='skills',
            taggable_type='Session'
        )

        skill_tags = models.Tag.objects.filter(
            id__in=[t.tag_id for t in taggings],
            hidden=False
        )
        
        # Add a multiple choice field for skills using tag IDs
        form.base_fields['skills'] = forms.MultipleChoiceField(
            choices=[(tag.id, tag.name) for tag in skill_tags],
            required=False,
            initial=[tag.id for tag in skill_tags if tag.name in obj.get_skills()] if obj else [],
            widget=forms.SelectMultiple(attrs={
                'class': 'vLargeTextField border bg-white font-medium min-w-20 rounded-md shadow-sm text-font-default-light text-sm focus:ring focus:ring-primary-300 focus:border-primary-600 focus:outline-none group-[.errors]:border-red-600 group-[.errors]:focus:ring-red-200 dark:bg-gray-900 dark:border-gray-700 dark:text-font-default-dark dark:focus:border-primary-600 dark:focus:ring-primary-700 dark:focus:ring-opacity-50 dark:group-[.errors]:border-red-500 dark:group-[.errors]:focus:ring-red-600/40 px-3 py-2 w-full max-w-4xl appearance-none expandable transition transition-height duration-75 ease-in-out',
                'size': '5'  # Show 5 options at once
            })
        )
        
        if 'volunteer_skills' in form.base_fields:
            skills_by_category = {}
            for skill in VolunteerSkill.objects.select_related('category').all():
                category_name = skill.category.name
                if category_name not in skills_by_category:
                    skills_by_category[category_name] = []
                skills_by_category[category_name].append((skill.id, skill.name))

            # Create choices with optgroups
            choices = [(category, skills) for category, skills in skills_by_category.items()]
            
            form.base_fields['volunteer_skills'].widget = forms.SelectMultiple(
                attrs={
                    'class': 'vLargeTextField border bg-white font-medium min-w-20 rounded-md shadow-sm',
                    'size': '15'  # Show more options at once
                }
            )
            form.base_fields['volunteer_skills'].choices = choices
        
        return form

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        
        if 'skills' in form.cleaned_data:
            # Clear existing skills
            models.Tagging.objects.filter(
                taggable_id=obj.id,
                taggable_type='Session',
                context='skills'
            ).delete()
            
            # Add new skills using tag IDs
            for tag_id in form.cleaned_data['skills']:
                models.Tagging.objects.create(
                    tag_id=tag_id,
                    taggable_id=obj.id,
                    taggable_type='Session',
                    context='skills',
                    created_at=obj.created_at
                )

class SessionInquiryAdmin(ModelAdmin):
    list_per_page = 25
    exclude = ('created_at', 'updated_at', 'archived', 'reason', 'npo_note', 'conference_line_id', 'time_slots')
    search_fields = ('id', 'session__organization__name', 'user__email')
    list_filter = ('state',)
    list_display = ('id', 'organization_name', 'user', 'state')
    raw_id_fields = ('user', 'session')
    actions = [generate_session_inquiry_report]

    def organization_name(self, obj):
        if obj.session:
            return obj.session.organization.name if obj.session.organization else ""
        return ""

    organization_name.short_description = 'Organization Name'

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.exclude(state=SessionInquiryState.DRAFT.value)

admin.site.register(models.Session, SessionAdmin)
admin.site.register(models.SessionInquiry, SessionInquiryAdmin)
