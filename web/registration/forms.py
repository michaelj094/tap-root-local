from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.utils.safestring import mark_safe
from django.urls import reverse

User = get_user_model()

class SignupForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=True)

    last_name = forms.CharField(max_length=30, required=True)

    email_confirmation = forms.EmailField(
        label="Confirm Email Address",
        required=True,
    )

    referral_source = forms.ChoiceField(
        choices=[
            ("", "Select..."),
            ("another_user", "Another Taproot Plus user"),
            ("corporate_partner", "Corporate or grantmaker partner"),
            ("facebook", "Facebook"),
            ("friend_colleague", "Friend or colleague"),
            ("instagram", "Instagram"),
            ("internet_search", "Internet search"),
            ("linkedin", "LinkedIn"),
            ("employer", "My employer"),
            ("professional_association", "Professional association (AIGA, SHRM, etc.)"),
            ("taproot_website", "Taproot Foundation website"),
            ("taproot_newsletter", "Taproot newsletter"),
            ("taproot_staff", "Taproot staff member"),
            ("taproot_webinar", "Taproot webinar"),
            ("twitter", "Twitter (X)"),
            ("volunteer_website", "Volunteer website (Idealist.org, VolunteerMatch.org, etc.)"),
            ("other", "Other"),
        ],
        label="Where did you hear about us?",
        required=True,
    )

    terms = forms.BooleanField(
        label=mark_safe(
            'I agree to the <a href="/terms" class="text-brand-blue underline" target="_blank">Terms of Service</a> '
            'and <a href="/privacy" class="text-brand-blue underline" target="_blank">Privacy Policy</a>'
        ),
        required=True
    )

    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "email",
            "email_confirmation",
            "password1",
            "password2",
            "referral_source",
            "terms",
        ]

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        email_confirmation = cleaned_data.get("email_confirmation")

        if email and email_confirmation and email != email_confirmation:
            raise forms.ValidationError("Email addresses must match.")

        return cleaned_data
