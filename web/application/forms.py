from django import forms


class ApplicationForm(forms.Form):
    professional_experience = forms.BooleanField(
        required=True,
        label="I have demonstrated professional experience in this topic area and feel confident sharing my expertise during this consultation call."
    )

    attendance_commitment = forms.BooleanField(
        required=True,
        label="I commit to attending this consultation session at the agreed upon time, or will give advance notice if I need to reschedule."
    )

    respect_commitment = forms.BooleanField(
        required=True,
        label="I will treat Taproot staff and partners with respect, and approach new ideas and perspectives with kindness and open-mindedness."
    )

    experience_description = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 4,
            'placeholder': 'I am excited to share my experience with you because...',
            'class': 'w-full px-3 py-2 text-gray-700 border rounded-lg focus:outline-none',
        }),
        label="Please share a few lines (2-5 sentences) about why your professional experience is a good fit for this volunteer opportunity.",
        max_length=500,
        min_length=50,
        required=True,
    )
