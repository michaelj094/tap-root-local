from django import forms

class NewsletterForm(forms.Form):
    text_field_classes = "w-[290px] h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey"
    textarea_classes = "w-full h-[150px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey"
    
    first_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': text_field_classes}))
    last_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': text_field_classes}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': text_field_classes}))
    website = forms.URLField(required=False, widget=forms.URLInput(attrs={'class': text_field_classes}))
    job_title = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': text_field_classes}))
    company = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': text_field_classes}))

    # Replace newsletter_type field with multiple checkbox fields
    newsletter_general = forms.BooleanField(
        required=False,
        label="I would like general updates on Taproot, skilled volunteering, and industry insights",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_nonprofit = forms.BooleanField(
        required=False,
        label="I'm with a nonprofit",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_volunteer = forms.BooleanField(
        required=False,
        label="I'm a skilled volunteer or would like to become one",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_funder = forms.BooleanField(
        required=False,
        label="I'm a grantmaker or funder",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_small_business = forms.BooleanField(
        required=False,
        label="I own a small business",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_corporate = forms.BooleanField(
        required=False,
        label="I work at a company interested in pro bono service programs",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )

class ContactForm(forms.Form):
    text_field_classes = "w-[290px] h-[56px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey"
    textarea_classes = "w-full h-[150px] rounded-[4px] flex flex-col items-start shrink-0 pl-4 py-1 text-text-secondary text-[18px] leading-[145%] font-serif border border-grey"
    
    first_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': text_field_classes}))
    last_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': text_field_classes}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': text_field_classes}))
    website = forms.URLField(required=False, widget=forms.URLInput(attrs={'class': text_field_classes}))
    job_title = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': text_field_classes}))
    company = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': text_field_classes}))
    type = forms.ChoiceField(
        choices=[
            ('account-issue', 'Taproot Plus account issue or question'),
            ('participation', 'Information on Taproot program participation'),
            ('company-volunteering', 'Bringing skills-based volunteering to my company'),
            ('philanthropy', 'Philanthropic partnerships or donations interest'),
            ('press', 'Media and press inquiry'),
            ('careers', 'Taproot careers or employment verification'),
            ('financial', 'Financial inquiry'),
            ('general', 'General Taproot inquiry'),
            ('other', 'Other'),
        ],
        widget=forms.Select(attrs={'class': text_field_classes + ' w-full'})
    )
    feedback = forms.CharField(required=False,widget=forms.Textarea(attrs={'class': textarea_classes}))
    
    # Replace newsletter_type field with multiple checkbox fields
    newsletter_general = forms.BooleanField(
        required=False,
        label="I would like general updates on Taproot, skilled volunteering, and industry insights",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_nonprofit = forms.BooleanField(
        required=False,
        label="I'm with a nonprofit",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_volunteer = forms.BooleanField(
        required=False,
        label="I'm a skilled volunteer or would like to become one",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_funder = forms.BooleanField(
        required=False,
        label="I'm a grantmaker or funder",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_small_business = forms.BooleanField(
        required=False,
        label="I own a small business",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_corporate = forms.BooleanField(
        required=False,
        label="I work at a company interested in pro bono service programs",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )

class GatedContentForm(forms.Form):
    first_name = forms.CharField(
        required=True,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'First Name'
        })
    )
    last_name = forms.CharField(
        required=True,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Last Name'
        })
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email'
        })
    )
    newsletter_general = forms.BooleanField(
        required=False,
        label="I would like general updates on Taproot, skilled volunteering, and industry insights",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1', 'checked': 'checked'})
    )
    newsletter_nonprofit = forms.BooleanField(
        required=False,
        label="I'm with a nonprofit",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_volunteer = forms.BooleanField(
        required=False,
        label="I'm a skilled volunteer or would like to become one",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_funder = forms.BooleanField(
        required=False,
        label="I'm a grantmaker or funder",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_small_business = forms.BooleanField(
        required=False,
        label="I own a small business",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )
    newsletter_corporate = forms.BooleanField(
        required=False,
        label="I work at a company interested in pro bono service programs",
        widget=forms.CheckboxInput(attrs={'class': 'mr-2 mt-1'})
    )