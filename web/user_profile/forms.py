from django import forms
from django.contrib.auth.models import User
from django_countries.fields import CountryField
from django_countries.widgets import CountrySelectWidget
from user_profile.models import UserRole

class UserProfileForm(forms.ModelForm):
    GENDER_CHOICES = [
        ("", "Make a selection"),
        ("Genderqueer", "Genderqueer"),
        ("Man", "Man"),
        ("Non-binary", "Non-binary"),
        ("Transgender", "Transgender"),
        ("Woman", "Woman"),
        ("Not listed", "A gender identity not listed here (please specify)"),
        ("Prefer not to say", "Prefer not to say"),
    ]

    RACE_ETHNICITY_CHOICES = [
        ("", "Make a selection"),
        ("Asian or Pacific Islander", "Asian or Pacific Islander"),
        ("Black or African American", "Black or African American"),
        ("Hispanic, Latine, or Spanish origin", "Hispanic, Latine, or Spanish origin"),
        (
            "Indigenous American or Alaska Native",
            "Indigenous American or Alaska Native",
        ),
        ("Middle Eastern or North African", "Middle Eastern or North African"),
        ("White", "White"),
        ("Prefer not to answer", "Prefer not to answer"),
        ("Prefer to self-describe", "Prefer to self-describe"),
    ]

    AGE_CHOICES = [
        ("", "Make a selection"),
        ("18-24", "18-24"),
        ("25-34", "25-34"),
        ("35-44", "35-44"),
        ("45-54", "45-54"),
        ("55-64", "55-64"),
        ("65-74", "65-74"),
        ("75+", "75+"),
        ("Prefer not to answer", "Prefer not to answer"),
    ]

    first_name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )

    last_name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )

    pronouns = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )
    primary_language = forms.CharField(
        max_length=50,
        required=False,
        initial="",
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )
    secondary_language = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )
    location_country = CountryField().formfield(
        initial="US",
        required=True,
        widget=CountrySelectWidget(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex items-center justify-end shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )
    location_city = forms.CharField(
        label="City",
        max_length=100,
        initial="",
        required=True,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )
    location_region = forms.CharField(
        max_length=100,
        initial="",
        label="State/Province/Region",
        required=True,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )
    role = forms.CharField(
        label="Professional Title",
        max_length=100,
        required=True,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
    )
    bio = forms.CharField(
        widget=forms.Textarea(
            attrs={
                "rows": 4,
                "class": "w-full h-[216px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
            }
        ),
        required=False,
        max_length=500,
        help_text="A short description of your personal and professional background. 2-5 sentences works great!",
    )
    linkedin_profile_url = forms.CharField(
        max_length=200,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
                "placeholder": "https://",
            }
        ),
        required=False,
    )
    resume_url = forms.CharField(
        max_length=200,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
                "placeholder": "https://",
            }
        ),
        required=False,
        label="Resume URL",
    )
    personal_portfolio_url = forms.CharField(
        max_length=200,
        widget=forms.TextInput(
            attrs={
                "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
                "placeholder": "https://",
            }
        ),
        required=False,
    )
    # gender_identity = forms.ChoiceField(
    #     choices=GENDER_CHOICES,
    #     widget=forms.Select(
    #         attrs={
    #             "class": "w-full h-[56px] rounded-[4px] flex items-center justify-end shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
    #         }
    #     ),
    #     required=False,
    #     label="What terms best express how you describe your gender identity?",
    # )

    # gender_identity_other = forms.CharField(
    #     max_length=100,
    #     required=False,
    #     widget=forms.TextInput(
    #         attrs={
    #             "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
    #         }
    #     ),
    #     label="Please describe your gender identity",
    # )

    # race_ethnicity = forms.ChoiceField(
    #     choices=RACE_ETHNICITY_CHOICES,
    #     widget=forms.Select(
    #         attrs={
    #             "class": "w-full h-[56px] rounded-[4px] flex items-center justify-end shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
    #         }
    #     ),
    #     required=False,
    #     label="Which best describes your race and/or ethnicity?",
    # )

    # race_ethnicity_self_describe = forms.CharField(
    #     max_length=100,
    #     required=False,
    #     widget=forms.TextInput(
    #         attrs={
    #             "class": "w-full h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
    #         }
    #     ),
    #     label="Please describe your race and/or ethnicity",
    # )

    # age = forms.ChoiceField(
    #     choices=AGE_CHOICES,
    #     widget=forms.Select(
    #         attrs={
    #             "class": "w-full h-[56px] rounded-[4px] flex items-center justify-end shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey",
    #         }
    #     ),
    #     required=False,
    #     label="What is your age?",
    # )

    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "location_country",
            "location_city",
            "location_region",
            "role",
            "bio",
            "linkedin_profile_url",
            "resume_url",
            "personal_portfolio_url",
            "pronouns",
            "primary_language",
            "secondary_language",
            # "gender_identity",
            # "gender_identity_other",
            # "race_ethnicity",
            # "race_ethnicity_self_describe",
            # "age",
        ]

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field.required:
                field.label = f"{field.label or field_name.replace('_', ' ').title()} *"
                field.widget.attrs["required"] = "required"
                field.widget.attrs["aria-required"] = "true"
                field.widget.attrs["class"] += " required-field"
                field.error_messages = {"required": f"{field.label} is required."}
            else:
                field.label = field.label or field_name.replace("_", " ").title()

        # self.fields['race_ethnicity_self_describe'].widget.attrs['data-self-describe'] = 'true'

        if user and hasattr(user, 'user_profile') and user.user_profile.user_role == UserRole.NON_PROFIT.value:
            self.fields.pop('resume_url', None)
            self.fields.pop('linkedin_profile_url', None)
            self.fields.pop('personal_portfolio_url', None)
            self.fields.pop('bio', None)

        if user and hasattr(user, 'user_profile') and user.user_profile.user_role == UserRole.VOLUNTEER.value:
            allowed_countries = [
                ('US', 'United States'), ('AU', 'Australia'), ('AT', 'Austria'), ('BE', 'Belgium'), 
                ('BG', 'Bulgaria'), ('CA', 'Canada'), ('HR', 'Croatia'), ('CY', 'Cyprus'), 
                ('CZ', 'Czechia'), ('DK', 'Denmark'), ('EE', 'Estonia'), ('FI', 'Finland'), 
                ('FR', 'France'), ('DE', 'Germany'), ('GR', 'Greece'), ('HU', 'Hungary'), 
                ('IN', 'India'), ('IE', 'Ireland'), ('IT', 'Italy'), ('LV', 'Latvia'), 
                ('LT', 'Lithuania'), ('LU', 'Luxembourg'), ('MT', 'Malta'), ('NL', 'Netherlands'), 
                ('PL', 'Poland'), ('PT', 'Portugal'), ('RO', 'Romania'), ('SK', 'Slovakia'), 
                ('SI', 'Slovenia'), ('ES', 'Spain'), ('SE', 'Sweden'), ('GB', 'United Kingdom')
            ]

            self.fields['location_country'].choices = allowed_countries
