from enum import Enum

from django.conf import settings
from localflavor.us.models import USStateField
from django.db import models
from django.contrib.postgres.fields import ArrayField
from user_profile.models import ProfileCategory, ProfileCategoryType


class OrganizationState(Enum):
    APPROVED = 'approved'
    REJECTED = 'rejected'
    APPLIED = 'applied'


class IssueArea(Enum):
    ANIMALS = 'Animals'
    ARTS = 'Arts, Culture, & Humanities'
    CIVIL_RIGHTS = 'Civil Rights & Social Justice'
    COMMUNITY = 'Community Development'
    DISASTER = 'Disaster Relief'
    DISEASE = 'Disease & Medical Research'
    DIVERSITY = 'Diversity & Inclusion'
    EDUCATION = 'Education'
    ENVIRONMENT = 'Environment'
    HEALTH = 'Health & Nutrition'
    HOUSING = 'Housing & Homelessness'
    HUNGER = 'Hunger & Food Insecurity'
    HUMAN_RIGHTS = 'Human Rights'
    LEGAL = 'Legal Services'
    LGBTQIA = 'LGBTQIA+'
    PARKS = 'Parks & Recreation'
    PEACE = 'International Peace & Security'
    PHILANTHROPY = 'Philanthropy & Capacity Building'
    SCIENCE = 'Science & Technology'
    SOCIAL = 'Social Services'
    VETERANS = 'Veterans'
    WOMEN = 'Women & Girls'
    WORKFORCE = 'Workforce Development'
    YOUTH = 'Youth Development'


class Organization(models.Model):
    ANNUAL_REVENUE_CHOICES = [
        ('', 'Make a selection'),
        ('$0-$25,000', '$0-$25,000'),
        ('$25,001-$100,000', '$25,001-$100,000'),
        ('$100,001-$250,000', '$100,001-$250,000'),
        ('$250,001-$1,000,000', '$250,001-$1,000,000'),
        ('$1,000,001-$2,500,000', '$1,000,001-$2,500,000'),
        ('$2,500,001-$5,000,000', '$2,500,001-$5,000,000'),
        ('$5,000,001-$10,000,000', '$5,000,001-$10,000,000'),
        ('$10,000,001-$20,000,000', '$10,000,001-$20,000,000'),
        ('$20,000,001+', '$20,000,001+'),
        ('Unknown', 'Unknown'),
        ('Prefer not to answer', 'Prefer not to answer'),
    ]

    EXECUTIVE_LEADERSHIP_CHOICES = [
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
    ]

    PROGRAM_IDENTIFICATION_CHOICES = [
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
    ]

    name = models.TextField(blank=True, null=True)
    website = models.TextField(blank=True, null=True)
    issue_area = models.TextField(blank=True, null=True)
    issue = models.ForeignKey(
        ProfileCategory,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='organizations',
        limit_choices_to={'type': ProfileCategoryType.CAUSE.value},
        help_text="Issue Area"
    )
    mission = models.TextField(blank=True, null=True)
    focus_area = ArrayField(
        models.CharField(max_length=100),
        blank=True,
        null=True,
        help_text="Program focus areas that the organization addresses"
    )
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    identification_number = models.TextField(blank=True, null=True)
    bytescale_id = models.CharField(blank=True, null=True)
    projects_completed_count = models.IntegerField(default=0)
    sponsor_id = models.IntegerField(blank=True, null=True)
    external_identification_confirmation = models.BooleanField(blank=True, null=True)
    state = models.CharField(
        max_length=20,
        choices=[(state.value, state.name.capitalize()) for state in OrganizationState],
        default=OrganizationState.APPLIED.value
    )
    location_city = models.CharField(max_length=100, blank=True, null=True)
    location_state = USStateField(blank=True, null=True)
    location_country = models.CharField(
        max_length=2,
        null=True,
        blank=True,
        help_text="Which region in your organization registered in?"
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="organization", blank=True, null=True, db_column="user_id")
    controversial = models.BooleanField(default=False)
    identification_authority = models.TextField(blank=True, null=True)
    created_by = models.CharField(blank=True, null=True)
    is_business = models.BooleanField(blank=True, null=True, default=False)
    team_size = models.CharField(blank=True, null=True)
    avg_yearly_revenue = models.CharField(blank=True, null=True)
    benefit_reason = models.TextField(blank=True, null=True)
    executive_leadership = ArrayField(
        models.CharField(max_length=20, choices=EXECUTIVE_LEADERSHIP_CHOICES),
        blank=True,
        null=True,
        help_text="Select all that apply for executive leadership representation"
    )
    program_identification = ArrayField(
        models.CharField(max_length=20, choices=PROGRAM_IDENTIFICATION_CHOICES),
        blank=True,
        null=True,
        help_text="Tell us more about the community that your organization serves. Let us know if 50% or more of your program participants identify as any of the following. Please select more than one if applicable."
    )

    class Meta:
        managed = True
        db_table = "organizations"
        unique_together = (("identification_number", "identification_authority"),)

    def __str__(self):
        max_name_length = 30
        truncated_name = self.name[:max_name_length] if self.name else ""
        if len(self.name or "") > max_name_length:
            truncated_name += "..."
        # return f"{truncated_name} ({self.id})"
        return f"{truncated_name} ({self.sponsor_id})"

    def get_issue_area_display(self):
        if self.issue:
            return IssueArea(self.issue).value
        return self.issue_area or ""

    def approve(self):
        self.state = OrganizationState.APPROVED.value
        self.save()


class PartnerOrganizationUser(models.Model):
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    user_id = models.IntegerField()
    partner_organization_id = models.IntegerField()
    uid = models.TextField(blank=True, null=True)
    agreed_at_tos = models.DateTimeField(blank=True, null=True)
    approved = models.BooleanField()
    admin = models.BooleanField()
    master_admin = models.BooleanField(blank=True, null=True)
    is_employee = models.BooleanField(blank=True, null=True)
    engagement = models.JSONField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'partner_organization_users'
        unique_together = (('partner_organization_id', 'user_id'),)


class PartnerOrganization(models.Model):
    name = models.TextField()
    slug = models.TextField(unique=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    description = models.TextField()
    site_url = models.TextField()
    image_id = models.TextField(blank=True, null=True)
    image_filename = models.TextField(blank=True, null=True)
    image_size = models.IntegerField(blank=True, null=True)
    image_content_type = models.TextField(blank=True, null=True)
    logo_id = models.TextField(blank=True, null=True)
    logo_filename = models.TextField(blank=True, null=True)
    logo_size = models.IntegerField(blank=True, null=True)
    logo_content_type = models.TextField(blank=True, null=True)
    relationship = models.TextField()
    terms = models.TextField(blank=True, null=True)
    saml_certificate = models.TextField(blank=True, null=True)
    saml_sign_in_uri = models.TextField(blank=True, null=True)
    admin_id = models.IntegerField(blank=True, null=True)
    enabled = models.BooleanField()
    email_domain = models.TextField(blank=True, null=True)
    signing_enabled = models.BooleanField(blank=True, null=True)
    show_info_text = models.BooleanField(blank=True, null=True)
    disable_email_confirmation = models.BooleanField(blank=True, null=True)
    us_only = models.BooleanField(blank=True, null=True)
    name_affix = models.JSONField(blank=True, null=True)
    partner_terms = models.CharField(blank=True, null=True)
    premium = models.BooleanField(blank=True, null=True)
    emails = ArrayField(models.CharField(max_length=255), blank=True, null=True)
    settings = models.JSONField(blank=True, null=True)
    alt_slug = models.CharField(blank=True, null=True)
    signature_method = models.CharField(blank=True, null=True)
    custom_css = models.TextField(blank=True, null=True)
    homepage_title = models.CharField(blank=True, null=True)
    extra_content = models.TextField(blank=True, null=True)
    sb_enabled = models.BooleanField(blank=True, null=True)
    is_password_enabled = models.BooleanField(blank=True, null=True)
    ru_enabled = models.BooleanField(blank=True, null=True)
    npo_terms = models.TextField(blank=True, null=True)
    dashboard_logo_id = models.IntegerField(blank=True, null=True)
    homepage_logo_id = models.IntegerField(blank=True, null=True)
    hotjar_code = models.CharField(blank=True, null=True)
    opportunity_default = models.BooleanField(blank=True, null=True)
    exclusion_period = models.IntegerField(blank=True, null=True)
    experience_language = models.TextField(blank=True, null=True)
    welcome_links = models.TextField(blank=True, null=True)
    is_partner = models.BooleanField(blank=True, null=True)
    partner_type = models.CharField(blank=True, null=True)
    smb_homepage = models.BooleanField(blank=True, null=True)
    pr_emails = models.BooleanField(blank=True, null=True)
    mpr_emails = models.BooleanField(blank=True, null=True)
    is_event_client = models.BooleanField(blank=True, null=True)
    bytescale_path = models.TextField(blank=True, null=True) # For logo
    homepage_bytescale_path = models.TextField(blank=True, null=True) # For homepage logo

    class Meta:
        managed = True
        db_table = 'partner_organizations'