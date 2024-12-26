from django import forms


class EmailPreferencesForm(forms.Form):
    project_check_ins = forms.BooleanField(
        label="Project check-ins from Taproot staff",
        required=False,
    )
    marketing_outreach = forms.BooleanField(
        label="Marketing Outreach",
        required=False,
    )
    unread_chat_messages = forms.BooleanField(
        label="Unread Chat Messages",
        required=False,
    )
    product_updates = forms.BooleanField(
        label="Taproot Plus Product and Feature Updates",
        required=False,
    )
    partner_funded_programs = forms.BooleanField(
        label="Participation in partner-funded programs",
        required=False,
    )
    user_research = forms.BooleanField(
        label="Participation in user research for Taproot Plus",
        required=False,
    )
