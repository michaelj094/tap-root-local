from django import forms

from .models import ProjectTemplate, Project, ProjectCategory

class ProjectConfirmationForm(forms.Form):
    lead_project = forms.BooleanField(
        label="I will be leading this project and working directly with our Taproot volunteer(s), not someone else in my organization.",
        required=False
    )
    ready_to_start = forms.BooleanField(
        label="I'm ready to start this project now. I will respond to volunteer applications promptly (whether it is a yes or a respectful decline).",
        required=False
    )
    act_as_client = forms.BooleanField(
        label="I'm prepared to act like a paying client. I've planned ahead for this partnership, will stick to deadlines, share honest and timely feedback, and can provide our volunteer(s) with the materials and/or internal knowledge they'll need to successfully create a deliverable.",
        required=False
    )
    avoid_scope_creep = forms.BooleanField(
        label="I'll avoid scope creep. I understand that this project must stay focused on the needs included in the project description. If new needs arise, I can request additional volunteer support from Taproot for that updated scope of work.",
        required=False
    )
    treat_with_respect = forms.BooleanField(
        label="I will treat Taproot staff and volunteers with respect, and approach new ideas and perspectives with kindness and open-mindedness.",
        required=False
    )


class ProjectForm(forms.ModelForm):
    # template = forms.ModelChoiceField(
    #     queryset=ProjectTemplate.objects.filter(is_archived=False),
    #     label="Use a template (optional)",
    #     required=False,
    #     empty_label="Select from our pre-scoped projects",
    #     widget=forms.Select(attrs={
    #         'class': 'w-full h-[56px] rounded-[4px] flex items-center justify-end shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey'
    #     }),
    #     to_field_name='title'
    # )

    project_category = forms.ModelChoiceField(
        queryset=ProjectCategory.objects.filter(enabled=True),
        label="What kind of support do you need?",
        widget=forms.Select(attrs={
            'class': 'w-full h-[56px] rounded-[4px] flex items-center justify-end shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey'
        }),
    )

    needs_accomplish = forms.CharField(
        label="What do you want to create with a skilled volunteer?",
        help_text="Tell us about the project you'd like to complete with a Taproot volunteer. Include specific details about the task(s) that you're hoping for a volunteer to assist with. Keep in mind that your volunteer partner will be sharing from 2-5 hours with you per week for a limited number of weeks.",
        widget=forms.Textarea(attrs={
            'class': 'w-full rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-2 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey',
            'placeholder': 'My goal for this Taproot Project is to create a...'
        }),
        required=True
    )

    needs_value = forms.CharField(
        label="How will you set this project up for success?",
        widget=forms.Textarea(attrs={
            'class': 'w-full rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-2 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey',
            'placeholder': 'My team and I have prepared for this project by...'
        }),
        required=True
    )

    needs_support = forms.CharField(
        label="How will this project support your organization’s mission?",
        help_text="Fill volunteers with confidence that you'll be a great pro bono partner! Tell us about the preparations you've made for this work (gaining internal buy-in, gathering materials, completing other related Taproot Plus Projects, etc.). Sharing how the project outcomes will be implemented by your team is also a great move.",
        widget=forms.Textarea(attrs={
            'class': 'w-full rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-2 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey',
            'placeholder': 'Through working with our organization on this project, the volunteer will support our mission by...'
        }),
        required=True
    )

    in_person = forms.BooleanField(
        label="This project must be done in person. This will significantly limit your volunteer pool. Use this option only for projects that require local work.",
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'm-0 w-[20px] h-[20px] rounded-[2px] flex items-center justify-center shrink-0 border border-grey'})
    )

    linkedin_promotion = forms.BooleanField(
        label="I'd like Taproot to promote my opportunity on LinkedIn. Learn more about leveraging Taproot’s partnership with LinkedIn to promote this Taproot Plus listing (free of cost) to relevant business professionals via LinkedIn.",
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'm-0 w-[20px] h-[20px] rounded-[2px] flex items-center justify-center shrink-0 border border-grey'})
    )

    # exclusive_access = forms.BooleanField(
    #     label="Offer [membership name] exclusive access to this project for 2 weeks. Your volunteer listing will be promoted to [membership name] employees for two weeks, after which it’s available to all volunteers on Taproot Plus.",
    #     required=False,
    #     widget=forms.CheckboxInput(attrs={'class': 'm-0 w-[20px] h-[20px] rounded-[2px] flex items-center justify-center shrink-0 border border-grey'})
    # )

    class Meta:
        model = Project
        fields = [
            'project_category', 'needs_accomplish', 'needs_value',
            'needs_support', 'in_person', 'linkedin_promotion'
        ]