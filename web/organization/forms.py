from django import forms
from django_countries.fields import CountryField
from django_countries.widgets import CountrySelectWidget
from .models import Organization
from localflavor.us.forms import USStateSelect
from user_profile.models import ProfileCategory, ProfileCategoryType
from django.utils.safestring import mark_safe



class OrganizationRegistrationForm(forms.ModelForm):
    ORGANIZATION_TYPE_CHOICES = [
        ('', 'Choose which best describes your organization'),
        ('US_501c3', 'We have our 501c3 status and EIN'),
        ('FISCAL_SPONSOR', 'We will provide our fiscal sponsor\'s EIN'),
        ('INTERNATIONAL', 'We are located outside the U.S. and will provide our relevant charity identification number'),
    ]

    COUNTRY_CHOICES = [
        ('', ''),
        ('US', 'United States'),
        ('CA', 'Canada'),
        ('EU', 'European Union'),
        ('IN', 'India'),
        ('GB', 'United Kingdom'),
    ]

    location_country = forms.ChoiceField(
        choices=COUNTRY_CHOICES,
        initial='',
        required=True,
        label="Which region is your organization registered in?",
        widget=forms.Select(attrs={
            'class': 'w-full p-2 border border-gray-300 rounded-md'
        })
    )

    identification_authority = forms.ChoiceField(
        choices=ORGANIZATION_TYPE_CHOICES,
        label=mark_safe("Choose which best describes your organization"),
        required=True,
        widget=forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    identification_number = forms.CharField(
        label=mark_safe("Employer Identification Number (EIN) <span id='ein-info-modal' />"),
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'XX-XXXXXXX',
            'class': 'w-full p-2 border border-gray-300 rounded-md'
        })
    )

    class Meta:
        model = Organization
        fields = ['location_country', 'identification_authority', 'identification_number']
        widgets = {
            'identification_number': forms.TextInput(attrs={
                # 'pattern': r'\d{2}-\d{7}',
                'placeholder': 'XX-XXXXXXX',
                'class': 'w-full p-2 border border-gray-300 rounded-md'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['identification_number'].label = 'Employer Identification Number (EIN) * <span id="ein-info-modal" />'

        for field_name, field in self.fields.items():
            if field.required:
                field.label = f"{field.label or field_name.replace('_', ' ').title()} *"
                field.widget.attrs['required'] = 'required'
                field.widget.attrs['aria-required'] = 'true'
                field.widget.attrs['class'] += ' required-field'
                field.error_messages = {'required': f'{field.label} is required.'}
            else:
                field.label = field.label or field_name.replace('_', ' ').title()


class OrganizationSetupForm(forms.ModelForm):
    MISSION_CHOICES = [
        ('Adult Education', 'Adult Education'),
        ('Advocacy & Human Rights', 'Advocacy & Human Rights'),
        ('Animals', 'Animals'),
        ('Arts, Culture, & Humanities', 'Arts, Culture, & Humanities'),
        ('BIPOC Support & Advocacy', 'BIPOC Support & Advocacy'),
        ('Civic Engagement', 'Civic Engagement'),
        ('Child Care', 'Child Care'),
        ('Child & Teenage Education', 'Child & Teenage Education'),
        ('Community Building', 'Community Building'),
        ('Criminal Justice Reform', 'Criminal Justice Reform'),
        ('Crisis Support', 'Crisis Support'),
        ('Disaster Relief & Response', 'Disaster Relief & Response'),
        ('Diversity, Equity, & Inclusion', 'Diversity, Equity, & Inclusion'),
        ('Domestic Violence', 'Domestic Violence'),
        ('Employment & Job Training', 'Employment & Job Training'),
        ('Environment & Conservation', 'Environment & Conservation'),
        ('Faith-Based', 'Faith-Based'),
        ('Grant-Making', 'Grant-Making'),
        ('Gun Violence', 'Gun Violence'),
        ('Healthcare', 'Healthcare'),
        ('Housing & Homelessness', 'Housing & Homelessness'),
        ('Human Services', 'Human Services'),
        ('Hunger', 'Hunger'),
        ('Immigrants & Refugees', 'Immigrants & Refugees'),
        ('International Relations', 'International Relations'),
        ('Legal & Justice', 'Legal & Justice'),
        ('LGBTQIA+', 'LGBTQIA+'),
        ('Literacy', 'Literacy'),
        ('Low-Income Communities', 'Low-Income Communities'),
        ('Media & Broadcasting', 'Media & Broadcasting'),
        ('Medical Research', 'Medical Research'),
        ('Mental Health & Wellness', 'Mental Health & Wellness'),
        ('Nonprofit Capacity Building', 'Nonprofit Capacity Building'),
        ('Nutrition', 'Nutrition'),
        ('Peace Keeping', 'Peace Keeping'),
        ('People with Disabilities', 'People with Disabilities'),
        ('Safety', 'Safety'),
        ('Secondary Education', 'Secondary Education'),
        ('Seniors', 'Seniors'),
        ('Social Justice', 'Social Justice'),
        ('Sports & Recreation', 'Sports & Recreation'),
        ('STEM Education', 'STEM Education'),
        ('Technology', 'Technology'),
        ('Veterans & Military Families', 'Veterans & Military Families'),
        ('Women\'s Rights', 'Women\'s Rights'),
        ('Youth Development', 'Youth Development'),
    ]

    name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    mission = forms.CharField(
        label="Mission",
        required=True,
        widget=forms.Textarea(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )
    
    focus_area = forms.MultipleChoiceField(
        required=True,
        choices=MISSION_CHOICES,
        label="Let's dig into that mission a bit more! Which of the following program focus areas does your organization address? Please select more than one if applicable.",
        widget=forms.SelectMultiple(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    website = forms.URLField(
        required=True,
        label="Website",
        widget=forms.URLInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    issue = forms.ModelChoiceField(
        queryset=ProfileCategory.objects.filter(type=ProfileCategoryType.CAUSE.value),
        required=True,
        widget=forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
    )

    location_city = forms.CharField(
        required=True,
        label="Which city?",
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    location_state = forms.CharField(
        required=True,
        label="Which state, region, or province is your organization based in?",
        widget=USStateSelect(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    avg_yearly_revenue = forms.ChoiceField(
        choices=Organization.ANNUAL_REVENUE_CHOICES,
        label="What is the current annual operating budget of your organization? Your best guess is fine!",
        widget=forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    executive_leadership = forms.MultipleChoiceField(
        required=False,
        choices=Organization.EXECUTIVE_LEADERSHIP_CHOICES,
        label="Help Taproot better understand the executive leadership make-up of your organization. Does the majority of the leadership at your organization (more than 50%) identify as any of the following? Please consider your Executive Team, CEO, and Board while answering this question. Select more than one if applicable.",
        widget=forms.SelectMultiple(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
    )

    program_identification = forms.MultipleChoiceField(
        required=False,
        choices=Organization.PROGRAM_IDENTIFICATION_CHOICES,
        label="Tell us more about the community that your organization serves. Let us know if 50% or more of your program participants identify as any of the following. Please select more than one if applicable.",
        widget=forms.SelectMultiple(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
    )

    class Meta:
        model = Organization
        fields = ['name', 'website', 'issue', 'mission', 'focus_area', 'location_state', 'location_city', 'avg_yearly_revenue', 'executive_leadership', 'program_identification']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
            'website': forms.URLInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].label = 'Organization Name'
        self.fields['issue'].label = 'Which one issue area best categorizes your organization\'s mission?'

        for field_name, field in self.fields.items():
            if field.required:
                field.label = f"{field.label or field_name.replace('_', ' ').title()} *"
                field.widget.attrs['required'] = 'required'
                field.widget.attrs['aria-required'] = 'true'
                field.widget.attrs['class'] += ' required-field'
                field.error_messages = {'required': f'{field.label} is required.'}
            else:
                field.label = field.label or field_name.replace('_', ' ').title()


class SmallBusinessSetupForm(forms.ModelForm):
    MISSION_CHOICES = [
        ('Adult Education', 'Adult Education'),
        ('Advocacy & Human Rights', 'Advocacy & Human Rights'),
        ('Animals', 'Animals'),
        ('Arts, Culture, & Humanities', 'Arts, Culture, & Humanities'),
        ('BIPOC Support & Advocacy', 'BIPOC Support & Advocacy'),
        ('Civic Engagement', 'Civic Engagement'),
        ('Child Care', 'Child Care'),
        ('Child & Teenage Education', 'Child & Teenage Education'),
        ('Community Building', 'Community Building'),
        ('Criminal Justice Reform', 'Criminal Justice Reform'),
        ('Crisis Support', 'Crisis Support'),
        ('Disaster Relief & Response', 'Disaster Relief & Response'),
        ('Diversity, Equity, & Inclusion', 'Diversity, Equity, & Inclusion'),
        ('Domestic Violence', 'Domestic Violence'),
        ('Employment & Job Training', 'Employment & Job Training'),
        ('Environment & Conservation', 'Environment & Conservation'),
        ('Faith-Based', 'Faith-Based'),
        ('Grant-Making', 'Grant-Making'),
        ('Gun Violence', 'Gun Violence'),
        ('Healthcare', 'Healthcare'),
        ('Housing & Homelessness', 'Housing & Homelessness'),
        ('Human Services', 'Human Services'),
        ('Hunger', 'Hunger'),
        ('Immigrants & Refugees', 'Immigrants & Refugees'),
        ('International Relations', 'International Relations'),
        ('Legal & Justice', 'Legal & Justice'),
        ('LGBTQIA+', 'LGBTQIA+'),
        ('Literacy', 'Literacy'),
        ('Low-Income Communities', 'Low-Income Communities'),
        ('Media & Broadcasting', 'Media & Broadcasting'),
        ('Medical Research', 'Medical Research'),
        ('Mental Health & Wellness', 'Mental Health & Wellness'),
        ('Nonprofit Capacity Building', 'Nonprofit Capacity Building'),
        ('Nutrition', 'Nutrition'),
        ('Peace Keeping', 'Peace Keeping'),
        ('People with Disabilities', 'People with Disabilities'),
        ('Safety', 'Safety'),
        ('Secondary Education', 'Secondary Education'),
        ('Seniors', 'Seniors'),
        ('Social Justice', 'Social Justice'),
        ('Sports & Recreation', 'Sports & Recreation'),
        ('STEM Education', 'STEM Education'),
        ('Technology', 'Technology'),
        ('Veterans & Military Families', 'Veterans & Military Families'),
        ('Women\'s Rights', 'Women\'s Rights'),
        ('Youth Development', 'Youth Development'),
    ]

    name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    mission = forms.CharField(
        label="Mission",
        required=True,
        widget=forms.Textarea(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )
    
    focus_area = forms.MultipleChoiceField(
        required=True,
        choices=MISSION_CHOICES,
        label="Let's dig into that mission a bit more! Which of the following program focus areas does your organization address? Please select more than one if applicable.",
        widget=forms.SelectMultiple(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    website = forms.URLField(
        required=True,
        label="Website",
        widget=forms.URLInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    issue = forms.ModelChoiceField(
        queryset=ProfileCategory.objects.filter(type=ProfileCategoryType.CAUSE.value),
        required=True,
        widget=forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
    )

    location_city = forms.CharField(
        required=True,
        label="Which city?",
        widget=forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    location_state = forms.CharField(
        required=True,
        label="Which state, region, or province is your organization based in?",
        widget=USStateSelect(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    avg_yearly_revenue = forms.ChoiceField(
        choices=Organization.ANNUAL_REVENUE_CHOICES,
        label="What is the current annual operating budget of your organization? Your best guess is fine!",
        widget=forms.Select(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'})
    )

    executive_leadership = forms.MultipleChoiceField(
        required=False,
        choices=Organization.EXECUTIVE_LEADERSHIP_CHOICES,
        label="Help Taproot better understand the executive leadership make-up of your organization. Does the majority of the leadership at your organization (more than 50%) identify as any of the following? Please consider your Executive Team, CEO, and Board while answering this question. Select more than one if applicable.",
        widget=forms.SelectMultiple(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
    )

    program_identification = forms.MultipleChoiceField(
        required=False,
        choices=Organization.PROGRAM_IDENTIFICATION_CHOICES,
        label="Tell us more about the community that your organization serves. Let us know if 50% or more of your program participants identify as any of the following. Please select more than one if applicable.",
        widget=forms.SelectMultiple(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
    )

    class Meta:
        model = Organization
        fields = ['name', 'website', 'issue', 'mission', 'focus_area', 'location_city', 'location_state', 'avg_yearly_revenue', 'executive_leadership', 'program_identification']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
            'website': forms.URLInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded-md'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].label = 'Organization Name'
        self.fields['issue'].label = 'Which one issue area best categorizes your organization\'s mission?'

        for field_name, field in self.fields.items():
            if field.required:
                field.label = f"{field.label or field_name.replace('_', ' ').title()} *"
                field.widget.attrs['required'] = 'required'
                field.widget.attrs['aria-required'] = 'true'
                field.widget.attrs['class'] += ' required-field'
                field.error_messages = {'required': f'{field.label} is required.'}
            else:
                field.label = field.label or field_name.replace('_', ' ').title()
