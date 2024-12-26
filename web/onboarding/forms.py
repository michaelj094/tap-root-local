from django import forms
from organization.models import Organization
from organization.models import ProfileCategory, ProfileCategoryType
from localflavor.us.forms import USStateSelect
from django.forms.widgets import CheckboxSelectMultiple
from django.utils.safestring import mark_safe

class SmallBusinessSetupForm(forms.ModelForm):
    identification_number = forms.CharField(
        label=mark_safe("Employer Identification Number (EIN) <span id='ein-info-modal' />"),
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
        help_text="Enter your Employer Identification Number (EIN)."
    )
    
    name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )
    
    mission = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 4,
            'class': 'w-full p-2 border border-gray-300 rounded-md'
        })
    )

    website = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
        help_text="Don't have a website? Share a link to a social media channel or online brochure."
    )

    INDUSTRY_CHOICES = [
        ('', 'Select an industry'),
        ('Administrative', 'Administrative'),
        ('Arts, entertainment, or recreation', 'Arts, entertainment, or recreation'),
        ('Cleaning services', 'Cleaning services'),
        ('Construction', 'Construction'),
        ('Consumer retail', 'Consumer retail'),
        ('Education', 'Education'),
        ('Farming or animals', 'Farming or animals'),
        ('Finance or insurance', 'Finance or insurance'),
        ('Health care and social assistance', 'Health care and social assistance'),
        ('Hospitality, accommodations, or food services', 'Hospitality, accommodations, or food services'),
        ('Legal services', 'Legal services'),
        ('Professional services or consulting', 'Professional services or consulting'),
        ('Real estate, rental, or leasing', 'Real estate, rental, or leasing'),
        ('Technology', 'Technology'),
        ('Transportation, automotive, or warehousing', 'Transportation, automotive, or warehousing'),
        ('Waste management', 'Waste management'),
    ]

    issue_area = forms.ChoiceField(
        choices=INDUSTRY_CHOICES,
        required=True,
        widget=forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
    )

    location_city = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    location_state = forms.CharField(
        widget=USStateSelect(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    year_founded = forms.RegexField(
        label="In what year was your organization founded?",
        regex=r'^\d{4}$',
        error_messages={'invalid': 'Please enter a valid 4-digit year.'},
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    avg_yearly_revenue = forms.ChoiceField(
        choices=Organization.ANNUAL_REVENUE_CHOICES,
        label="What is the current annual operating budget of your organization? Your best guess is fine!",
        widget=forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    team_size = forms.ChoiceField(
        choices=[
            ('0', '0'),
            ('1-5', '1-5'),
            ('6-25', '6-25'),
            ('26-100', '26-100'),
            ('101-500', '101-500'),
            ('500+', '500+'),
        ],
        label="What is your organization's staff size?",
        widget=forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    leadership_makeup = forms.MultipleChoiceField(
        choices=[
            ('NONE', 'We do not identify as any of the following'),
            ('ASIAN', 'Asian or Pacific Islander-led'),
            ('BLACK', 'Black or African American-led'),
            ('INDIGENOUS', 'Indigenous American or Alaska Native-led'),
            ('HISPANIC', 'Hispanic, Latine, or Spanish-led'),
            ('MENA', 'Middle Eastern or North African-led'),
            ('DISABLED', 'Disabled-led'),
            ('LGBTQIA', 'LGBTQIA+-led'),
            ('IMMIGRANT', 'Immigrant-led'),
            ('SENIOR', 'Senior-led'),
            ('VETERAN', 'Veteran-led'),
            ('WOMEN', 'Women-led'),
            ('YOUTH', 'Youth-led'),
            ('UNSURE', 'Unsure'),
            ('PREFER_NOT_TO_ANSWER', 'Prefer not to answer'),
            ('PREFER_TO_SELF_DESCRIBE', 'Prefer to self-describe'),
        ],
        label="Help Taproot better understand the executive leadership make-up of your organization. Does the majority of the leadership at your organization (more than 50%) identify as any of the following? Please consider your Executive Team, CEO, and Board while answering this question. Select more than one if applicable.",
        widget=CheckboxSelectMultiple(attrs={'class': 'form-checkbox'}),
        required=False
    )

    leadership_makeup_other = forms.CharField(
        label="",
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md', 'id': 'leadership-makeup-other', 'style': 'display: none;'}),
        required=False
    )

    community_served = forms.MultipleChoiceField(
        choices=[
            ('ASIAN', 'Asian or Pacific Islander'),
            ('BLACK', 'Black or African American'),
            ('INDIGENOUS', 'Indigenous American or Alaska Native'),
            ('LATINE', 'Latine'),
            ('MENA', 'Middle Eastern or North African'),
            ('DISABLED', 'Disabled'),
            ('LGBTQ', 'LGBTQ+'),
            ('IMMIGRANT', 'Immigrant'),
            ('LOW_INCOME', 'Populations living at or below the Federal Poverty Guidelines'),
            ('SENIOR', 'Senior'),
            ('VETERAN', 'Veteran'),
            ('WOMEN', 'Women'),
            ('YOUTH', 'Youth'),
            ('UNSURE', 'Unsure'),
            ('PREFER_NOT_TO_ANSWER', 'Prefer not to answer'),
            ('PREFER_TO_SELF_DESCRIBE', 'Prefer to self-describe'),
        ],
        label="Tell us more about the community that your organization serves. Let us know if 50% or more of your program participants identify as any of the following. Please select more than one if applicable.",
        widget=CheckboxSelectMultiple(attrs={'class': 'form-checkbox'}),
        required=False
    )

    community_served_other = forms.CharField(
        label="",
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md', 'id': 'community-served-other', 'style': 'display: none;'}),
        required=False
    )

    class Meta:
        model = Organization
        fields = ['identification_number', 'name', 'mission', 'website', 'issue_area', 'location_city', 'location_state', 'year_founded', 'avg_yearly_revenue', 'team_size', 'leadership_makeup', 'leadership_makeup_other', 'community_served', 'community_served_other']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
            'website': forms.URLInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].label = 'Organization Name'
        self.fields['website'].label = 'Website'
        self.fields['issue_area'].label = 'Which industry does your small business work in?'
        self.fields['mission'].label = 'Mission'
        self.fields['location_city'].label = 'Which city?'
        self.fields['location_state'].label = 'Which state is your organization based in?'

        for field_name, field in self.fields.items():
            if field.required:
                field.label = f"{field.label or field_name.replace('_', ' ').title()} *"
                field.widget.attrs['required'] = 'required'
                field.widget.attrs['aria-required'] = 'true'
                field.widget.attrs['class'] += ' required-field'
                field.error_messages = {'required': f'{field.label} is required.'}
            else:
                field.label = field.label or field_name.replace('_', ' ').title()

        self.fields['leadership_makeup_other'].label = ''
        self.fields['community_served_other'].label = ''
