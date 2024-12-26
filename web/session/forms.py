from django import forms
from django.utils import timezone
import pytz

from .models import SessionInquiry
from user_profile.models import ProfileCategory, ProfileCategoryType
from project.models import ProjectCategory
from project.models import ProjectInquiry
from .models import Session

class ProjectScheduleForm(forms.ModelForm):
    scheduled_for = forms.ChoiceField(choices=[], required=True, widget=forms.RadioSelect)

    class Meta:
        model = ProjectInquiry
        fields = ['scheduled_for']
        
    def __init__(self, *args, **kwargs):
        super(ProjectScheduleForm, self).__init__(*args, **kwargs)
        if self.instance and self.instance.time_slots:
            # Get user's timezone from their profile
            user_profile = self.instance.user.user_profile if (self.instance.user and hasattr(self.instance.user, 'user_profile')) else None
            user_tz = None
            
            if user_profile and user_profile.timezone_identifier:
                try:
                    user_tz = pytz.timezone(user_profile.timezone_identifier)
                except pytz.exceptions.UnknownTimeZoneError:
                    # Fallback to UTC if timezone_identifier is invalid
                    user_tz = pytz.UTC
            else:
                # Fallback to UTC if no timezone_identifier
                user_tz = pytz.UTC

            self.fields['scheduled_for'].choices = [
                (
                    slot,
                    # Convert UTC time to user's timezone for display
                    slot.astimezone(user_tz).strftime('%A, %B %d at %I:%M %p (%Z)')
                ) 
                for slot in self.instance.time_slots
            ]


class ScheduleForm(forms.ModelForm):
    scheduled_for = forms.ChoiceField(choices=[], required=True, widget=forms.RadioSelect)

    class Meta:
        model = SessionInquiry
        fields = ['scheduled_for']

    def __init__(self, *args, **kwargs):
        super(ScheduleForm, self).__init__(*args, **kwargs)
        if self.instance and self.instance.time_slots:
            # Get user's timezone from their profile
            user_profile = self.instance.user.user_profile if (self.instance.user and hasattr(self.instance.user, 'user_profile')) else None
            user_tz = None
            
            if user_profile and user_profile.timezone_identifier:
                try:
                    user_tz = pytz.timezone(user_profile.timezone_identifier)
                except pytz.exceptions.UnknownTimeZoneError:
                    # Fallback to UTC if timezone_identifier is invalid
                    user_tz = pytz.UTC
            else:
                # Fallback to UTC if no timezone_identifier
                user_tz = pytz.UTC

            self.fields['scheduled_for'].choices = [
                (
                    slot,
                    # Convert UTC time to user's timezone for display
                    slot.astimezone(user_tz).strftime('%A, %B %d at %I:%M %p (%Z)')
                ) 
                for slot in self.instance.time_slots
            ]


class SessionForm(forms.ModelForm):
    SUPPORT_TYPE_CHOICES = [
        ('brainstorming', 'Brainstorming'),
        ('project_planning', 'Project Planning'),
        ('problem_solving', 'Problem Solving'),
        ('training', 'Training'),
        ('other', 'Other')
    ]

    advice_type = forms.ChoiceField(
        choices=SUPPORT_TYPE_CHOICES,
        label="How will a volunteer support you during this Taproot Plus Session?",
        widget=forms.Select(attrs={'class': 'w-full h-[56px] rounded-[4px] flex items-center justify-end shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey'})
    )
    
    project_category = forms.ModelChoiceField(
        queryset=ProjectCategory.objects.filter(enabled=True),
        label="Which area would you like advice in?",
        widget=forms.Select(attrs={
            'class': 'w-full h-[56px] rounded-[4px] flex items-center justify-end shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey'
        }),
        required=True
    )

    # project_category = forms.ModelChoiceField(
    #     queryset=ProfileCategory.objects.all().exclude(type=ProfileCategoryType.CAUSE.value),
    #     label="Which area would you like advice in?",
    #     required=True
    # )

    # skills = forms.ModelMultipleChoiceField(
    #     queryset=ProfileCategory.objects.filter(type=ProfileCategoryType.PROFESSIONAL_STRENGTH.value),
    #     label="Which volunteer skill(s) are you hoping to utilize during this call?",
    #     widget=forms.CheckboxSelectMultiple(attrs={'class': 'h-[140px]'})
    # )

    description = forms.CharField(
        label="What is your goal for this Taproot Plus Session?",
        widget=forms.Textarea(attrs={'class': '', 'placeholder': 'During this 60-minute consultation call, I would like to discuss...'})
    )

    agree_participation = forms.BooleanField(
        label="I’m ready to participate in consultation sessions now. I will respond to volunteer applications promptly (whether it is a yes or a respectful decline).",
        required=True
    )

    agree_scope_creep = forms.BooleanField(
        label="I’ll avoid scope creep. I understand that Taproot Plus Sessions are one-hour calls for advice or project scoping support and do not commit that volunteer to working with my organization beyond the Session. If I need more in-depth support, I understand that I should request a Taproot Plus Project instead.",
        required=True
    )

    agree_respect = forms.BooleanField(
        label="I will treat Taproot staff and volunteers with respect, and approach new ideas and perspectives with kindness and open-mindedness.",
        required=True
    )

    class Meta:
        model = Session
        fields = ['advice_type', 'project_category', 'description', 'agree_participation', 'agree_scope_creep', 'agree_respect']
