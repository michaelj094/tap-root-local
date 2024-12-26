# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


# class ActiveStorageAttachments(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     name = models.CharField()
#     record_type = models.CharField()
#     record_id = models.BigIntegerField()
#     blob = models.ForeignKey('ActiveStorageBlobs', models.DO_NOTHING)
#     created_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'active_storage_attachments'
#         unique_together = (('record_type', 'record_id', 'name', 'blob'),)


# class ActiveStorageBlobs(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     key = models.CharField(unique=True)
#     filename = models.CharField()
#     content_type = models.CharField(blank=True, null=True)
#     metadata = models.TextField(blank=True, null=True)
#     byte_size = models.BigIntegerField()
#     checksum = models.CharField()
#     created_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'active_storage_blobs'


class ActivityImages(models.Model):
    id = models.BigAutoField(primary_key=True)
    imageable_type = models.CharField(blank=True, null=True)
    imageable_id = models.BigIntegerField(blank=True, null=True)
    image_id = models.CharField(blank=True, null=True)
    image_filename = models.CharField(blank=True, null=True)
    image_size = models.CharField(blank=True, null=True)
    image_content_type = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'activity_images'


class ActivityInquiries(models.Model):
    id = models.BigAutoField(primary_key=True)
    state = models.TextField(blank=True, null=True)
    application = models.TextField(blank=True, null=True)
    inquirable_type = models.CharField(blank=True, null=True)
    inquirable_id = models.BigIntegerField(blank=True, null=True)
    user_id = models.BigIntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    recruiter_notes = models.TextField(blank=True, null=True)
    role = models.CharField(blank=True, null=True)
    archived = models.BooleanField(blank=True, null=True)
    inbound_source = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'activity_inquiries'
        unique_together = (('user_id', 'inquirable_id', 'inquirable_type'),)


class ActivityLocations(models.Model):
    id = models.BigAutoField(primary_key=True)
    city = models.CharField(blank=True, null=True)
    state = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'activity_locations'


class ActivityTypes(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(blank=True, null=True)
    description = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'activity_types'


class AdminBanners(models.Model):
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    description = models.TextField()
    url = models.TextField()
    enabled = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'admin_banners'


class AdminNotices(models.Model):
    kind = models.TextField()
    description = models.TextField(blank=True, null=True)
    admin_id = models.IntegerField(blank=True, null=True)
    resolved_at = models.DateTimeField(blank=True, null=True)
    noticeable_type = models.CharField()
    noticeable_id = models.IntegerField()
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'admin_notices'


class AdminReports(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    admin_id = models.BigIntegerField(blank=True, null=True)
    kind = models.TextField()
    filename = models.TextField()
    started_at = models.DateTimeField(blank=True, null=True)
    completed_at = models.DateTimeField(blank=True, null=True)
    filters = models.JSONField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'admin_reports'


class Admins(models.Model):
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    uid = models.TextField(unique=True)
    data = models.JSONField(blank=True, null=True)
    approved_at = models.DateTimeField(blank=True, null=True)
    approved_by_id = models.IntegerField(blank=True, null=True)
    super_admin = models.BooleanField()
    recruiter = models.BooleanField(blank=True, null=True)
    security_role_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'admins'


class AhoyEvents(models.Model):
    id = models.BigAutoField(primary_key=True)
    visit_id = models.BigIntegerField(blank=True, null=True)
    user_id = models.BigIntegerField(blank=True, null=True)
    name = models.CharField(blank=True, null=True)
    properties = models.JSONField(blank=True, null=True)
    time = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ahoy_events'


class AhoyVisits(models.Model):
    id = models.BigAutoField(primary_key=True)
    visit_token = models.CharField(unique=True, blank=True, null=True)
    visitor_token = models.CharField(blank=True, null=True)
    user_id = models.BigIntegerField(blank=True, null=True)
    ip = models.CharField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    referrer = models.TextField(blank=True, null=True)
    referring_domain = models.CharField(blank=True, null=True)
    landing_page = models.TextField(blank=True, null=True)
    browser = models.CharField(blank=True, null=True)
    os = models.CharField(blank=True, null=True)
    device_type = models.CharField(blank=True, null=True)
    country = models.CharField(blank=True, null=True)
    region = models.CharField(blank=True, null=True)
    city = models.CharField(blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    utm_source = models.CharField(blank=True, null=True)
    utm_medium = models.CharField(blank=True, null=True)
    utm_term = models.CharField(blank=True, null=True)
    utm_content = models.CharField(blank=True, null=True)
    utm_campaign = models.CharField(blank=True, null=True)
    app_version = models.CharField(blank=True, null=True)
    os_version = models.CharField(blank=True, null=True)
    platform = models.CharField(blank=True, null=True)
    started_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'ahoy_visits'


class AnnouncementImages(models.Model):
    id = models.BigAutoField(primary_key=True)
    image_id = models.CharField(blank=True, null=True)
    image_filename = models.CharField(blank=True, null=True)
    image_size = models.IntegerField(blank=True, null=True)
    image_content_type = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    imageable_type = models.CharField(blank=True, null=True)
    imageable_id = models.BigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'announcement_images'


class Announcements(models.Model):
    id = models.BigAutoField(primary_key=True)
    announcement_type = models.CharField(blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)
    name = models.CharField(blank=True, null=True)
    date_range = models.JSONField(blank=True, null=True)
    appearance_frequency = models.CharField(blank=True, null=True)
    header = models.CharField(blank=True, null=True)
    body = models.TextField(blank=True, null=True)
    action_text = models.CharField(blank=True, null=True)
    action_url = models.CharField(blank=True, null=True)
    partner_id = models.IntegerField(blank=True, null=True)
    user_group = models.TextField(blank=True, null=True)  # This field type is a guess.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    others = models.JSONField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'announcements'


class ApiCallbacks(models.Model):
    id = models.BigAutoField(primary_key=True)
    payload = models.TextField(blank=True, null=True)  # This field type is a guess.
    partner_organization = models.ForeignKey('PartnerOrganizations', models.DO_NOTHING, blank=True, null=True)
    kind = models.CharField(blank=True, null=True)
    state = models.CharField(blank=True, null=True)
    enqueued_at = models.DateTimeField(blank=True, null=True)
    response_body = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    retry_count = models.IntegerField(blank=True, null=True)
    method = models.CharField(blank=True, null=True)
    transaction_id = models.IntegerField(blank=True, null=True)
    event = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'api_callbacks'


class ApiSpecs(models.Model):
    id = models.BigAutoField(primary_key=True)
    partner_organization = models.ForeignKey('PartnerOrganizations', models.DO_NOTHING, blank=True, null=True)
    events = models.TextField(blank=True, null=True)  # This field type is a guess.
    callback_urls = models.TextField(blank=True, null=True)  # This field type is a guess.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    api_key = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'api_specs'


class ApiUsers(models.Model):
    name = models.TextField(unique=True)
    encrypted_token_backup = models.TextField()
    resources = models.JSONField()
    approved_at = models.DateTimeField(blank=True, null=True)
    token_temp = models.TextField(blank=True, null=True)
    encrypted_token = models.TextField(blank=True, null=True)
    encrypted_token_iv = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'api_users'


class ArInternalMetadata(models.Model):
    key = models.CharField(primary_key=True)
    value = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'ar_internal_metadata'


class Availabilities(models.Model):
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    user_id = models.IntegerField()
    start_time = models.IntegerField()
    end_time = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'availabilities'


# class BlazerAudits(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     user_id = models.BigIntegerField(blank=True, null=True)
#     query_id = models.BigIntegerField(blank=True, null=True)
#     statement = models.TextField(blank=True, null=True)
#     data_source = models.CharField(blank=True, null=True)
#     created_at = models.DateTimeField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'blazer_audits'


# class BlazerChecks(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     creator_id = models.BigIntegerField(blank=True, null=True)
#     query_id = models.BigIntegerField(blank=True, null=True)
#     state = models.CharField(blank=True, null=True)
#     schedule = models.CharField(blank=True, null=True)
#     emails = models.TextField(blank=True, null=True)
#     slack_channels = models.TextField(blank=True, null=True)
#     check_type = models.CharField(blank=True, null=True)
#     message = models.TextField(blank=True, null=True)
#     last_run_at = models.DateTimeField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'blazer_checks'


# class BlazerDashboardQueries(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     dashboard_id = models.BigIntegerField(blank=True, null=True)
#     query_id = models.BigIntegerField(blank=True, null=True)
#     position = models.IntegerField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'blazer_dashboard_queries'


# class BlazerDashboards(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     creator_id = models.BigIntegerField(blank=True, null=True)
#     name = models.TextField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'blazer_dashboards'


# class BlazerQueries(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     creator_id = models.BigIntegerField(blank=True, null=True)
#     name = models.CharField(blank=True, null=True)
#     description = models.TextField(blank=True, null=True)
#     statement = models.TextField(blank=True, null=True)
#     data_source = models.CharField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'blazer_queries'


class CampaignUsers(models.Model):
    user_id = models.IntegerField(blank=True, null=True)
    campaign_id = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'campaign_users'
        unique_together = (('campaign_id', 'user_id'),)


class Campaigns(models.Model):
    name = models.TextField()
    slug = models.TextField(unique=True)
    description = models.TextField()
    site_url = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    image_id = models.TextField(blank=True, null=True)
    image_filename = models.TextField(blank=True, null=True)
    image_size = models.IntegerField(blank=True, null=True)
    image_content_type = models.TextField(blank=True, null=True)
    logo_id = models.TextField(blank=True, null=True)
    logo_filename = models.TextField(blank=True, null=True)
    logo_size = models.IntegerField(blank=True, null=True)
    logo_content_type = models.TextField(blank=True, null=True)
    relationship = models.TextField()

    class Meta:
        managed = False
        db_table = 'campaigns'


class CategoryJoins(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_category = models.ForeignKey('ProjectCategories', models.DO_NOTHING, blank=True, null=True)
    categorizable_type = models.CharField(blank=True, null=True)
    categorizable_id = models.BigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'category_joins'
        unique_together = (('project_category', 'categorizable_id', 'categorizable_type'),)


# class Chats(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     chattable_type = models.CharField(blank=True, null=True)
#     chattable_id = models.IntegerField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()
#     users = models.TextField(blank=True, null=True)  # This field type is a guess.

#     class Meta:
#         managed = False
#         db_table = 'chats'


class Checkins(models.Model):
    project_id = models.IntegerField()
    user_id = models.IntegerField(blank=True, null=True)
    kind = models.TextField()
    status = models.TextField()
    token = models.TextField(unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    admin_id = models.IntegerField(blank=True, null=True)
    resolved_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'checkins'


class ConsultantExperiences(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField()
    company = models.CharField()
    short_desc = models.CharField()
    from_month = models.CharField()
    from_year = models.CharField()
    to_month = models.CharField(blank=True, null=True)
    to_year = models.CharField(blank=True, null=True)
    city = models.CharField()
    state = models.CharField()
    currently_here = models.BooleanField(blank=True, null=True)
    consultant_profile = models.ForeignKey('ConsultantProfiles', models.DO_NOTHING, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'consultant_experiences'


class ConsultantProfiles(models.Model):
    id = models.BigAutoField(primary_key=True)
    headline = models.CharField(blank=True, null=True)
    short_desc = models.CharField(blank=True, null=True)
    languages = models.CharField(blank=True, null=True)
    about = models.TextField(blank=True, null=True)
    user = models.OneToOneField('Users', models.DO_NOTHING, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'consultant_profiles'


class ConsultantRatings(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_inquiry = models.ForeignKey('ProjectInquiries', models.DO_NOTHING, blank=True, null=True)
    recommend = models.BooleanField()
    anonymous = models.BooleanField()
    review = models.TextField(blank=True, null=True)
    score = models.IntegerField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'consultant_ratings'


class Conversions(models.Model):
    service = models.TextField(blank=True, null=True)
    channel = models.TextField(blank=True, null=True)
    campaign = models.TextField(blank=True, null=True)
    context = models.TextField(blank=True, null=True)
    terms = models.TextField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    convertible_type = models.CharField(blank=True, null=True)
    convertible_id = models.IntegerField(blank=True, null=True)
    source_created_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    city = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'conversions'


class CorporateRecommendations(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_id = models.BigIntegerField(blank=True, null=True)
    reason = models.CharField(blank=True, null=True)
    context = models.CharField(blank=True, null=True)
    project_ids = models.TextField(blank=True, null=True)  # This field type is a guess.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'corporate_recommendations'


class CtaMarketingPages(models.Model):
    id = models.BigAutoField(primary_key=True)
    marketing_page_id = models.BigIntegerField(blank=True, null=True)
    cta_id = models.BigIntegerField(blank=True, null=True)
    position = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'cta_marketing_pages'


class Ctas(models.Model):
    id = models.BigAutoField(primary_key=True)
    type = models.CharField(blank=True, null=True)
    title = models.CharField(blank=True, null=True)
    text = models.CharField(blank=True, null=True)
    placeholder_image = models.CharField(blank=True, null=True)
    link = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'ctas'


class CustomEmails(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(blank=True, null=True)
    subject = models.CharField(blank=True, null=True)
    pretext = models.CharField(blank=True, null=True)
    details = models.TextField(blank=True, null=True)
    scheduled_for = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    enqueued_at = models.DateTimeField(blank=True, null=True)
    recipient_count = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'custom_emails'


class CustomProjects(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_title = models.CharField(blank=True, null=True)
    project_description = models.TextField(blank=True, null=True)
    volunteer_chars = models.TextField(blank=True, null=True)
    project_challenge = models.TextField(blank=True, null=True)
    volunteer_delivery = models.TextField(blank=True, null=True)
    application_date = models.DateTimeField(blank=True, null=True)
    state = models.TextField()
    activity_type = models.ForeignKey(ActivityTypes, models.DO_NOTHING, blank=True, null=True)
    activity_location = models.ForeignKey(ActivityLocations, models.DO_NOTHING, blank=True, null=True)
    partner_organization = models.ForeignKey('PartnerOrganizations', models.DO_NOTHING, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    engagement_type = models.CharField()
    duration = models.CharField()
    event_date = models.DateTimeField(blank=True, null=True)
    start_time = models.CharField(blank=True, null=True)
    end_time = models.CharField(blank=True, null=True)
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    completion_survey = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'custom_projects'


class EmailBlacklists(models.Model):
    email = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    reason = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'email_blacklists'


class EmailStats(models.Model):
    id = models.BigAutoField(primary_key=True)
    delivered_at = models.DateTimeField(blank=True, null=True)
    kind = models.CharField(blank=True, null=True)
    processed = models.BigIntegerField(blank=True, null=True)
    delivered = models.BigIntegerField(blank=True, null=True)
    dropped = models.BigIntegerField(blank=True, null=True)
    bounce = models.BigIntegerField(blank=True, null=True)
    open = models.BigIntegerField(blank=True, null=True)
    spamreport = models.BigIntegerField(blank=True, null=True)
    partner_organization = models.ForeignKey('PartnerOrganizations', models.DO_NOTHING, blank=True, null=True)
    last_datetime = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'email_stats'


class EmailSubscriptions(models.Model):
    id = models.BigAutoField(primary_key=True)
    email = models.CharField(blank=True, null=True)
    usertype = models.CharField(blank=True, null=True)
    remote_ip = models.CharField(blank=True, null=True)
    timezone_identifier = models.CharField(blank=True, null=True)
    location_ip = models.TextField(blank=True, null=True)  # This field type is a guess.
    agreed_to_tos = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    reason = models.CharField(blank=True, null=True)
    industry = models.CharField(blank=True, null=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'email_subscriptions'


class EventRecommendations(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    activity_id = models.IntegerField(blank=True, null=True)
    activity_type = models.CharField(blank=True, null=True)
    context = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'event_recommendations'


class EventUsers(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    off_platform_event = models.ForeignKey('OffPlatformEvents', models.DO_NOTHING, blank=True, null=True)
    value = models.DecimalField(max_digits=65535, decimal_places=65535, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    hours = models.IntegerField(blank=True, null=True)
    participant_type = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'event_users'


# class Favorites(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     project = models.ForeignKey('Projects', models.DO_NOTHING, blank=True, null=True)
#     user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()
#     favoritable_type = models.CharField(blank=True, null=True)
#     favoritable_id = models.BigIntegerField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'favorites'


class FeatureUpdates(models.Model):
    id = models.BigAutoField(primary_key=True)
    admin = models.ForeignKey(Admins, models.DO_NOTHING, blank=True, null=True)
    title = models.CharField(blank=True, null=True)
    content = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'feature_updates'


# class Feedbacks(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     feedback_type = models.TextField(blank=True, null=True)
#     importance = models.IntegerField(blank=True, null=True)
#     feedback_text = models.TextField(blank=True, null=True)
#     nps_score = models.IntegerField(blank=True, null=True)
#     user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()
#     admin = models.ForeignKey(Admins, models.DO_NOTHING, blank=True, null=True)
#     archived = models.BooleanField(blank=True, null=True)
#     image_id = models.CharField(blank=True, null=True)
#     image_filename = models.CharField(blank=True, null=True)
#     image_size = models.CharField(blank=True, null=True)
#     image_content_type = models.CharField(blank=True, null=True)
#     category = models.CharField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'feedbacks'


class HowItWorkMarketingPages(models.Model):
    id = models.BigAutoField(primary_key=True)
    how_it_work_id = models.BigIntegerField(blank=True, null=True)
    marketing_page_id = models.BigIntegerField(blank=True, null=True)
    position = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'how_it_work_marketing_pages'


class HowItWorks(models.Model):
    id = models.BigAutoField(primary_key=True)
    image = models.CharField(blank=True, null=True)
    text = models.CharField(blank=True, null=True)
    title = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'how_it_works'


class Identities(models.Model):
    password_digest = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    user_id = models.IntegerField(unique=True)
    login_attempts = models.IntegerField(blank=True, null=True)
    unlock_in = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'identities'


class Impressions(models.Model):
    id = models.BigAutoField(primary_key=True)
    impressionable_type = models.CharField(blank=True, null=True)
    impressionable_id = models.IntegerField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    controller_name = models.CharField(blank=True, null=True)
    action_name = models.CharField(blank=True, null=True)
    view_name = models.CharField(blank=True, null=True)
    request_hash = models.CharField(blank=True, null=True)
    ip_address = models.CharField(blank=True, null=True)
    session_hash = models.CharField(blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    referrer = models.TextField(blank=True, null=True)
    params = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'impressions'


# class LinkedinConnections(models.Model):
#     uid = models.TextField(unique=True, blank=True, null=True)
#     user_id = models.IntegerField(blank=True, null=True)
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)
#     data = models.JSONField(blank=True, null=True)
#     encrypted_token_backup = models.TextField(blank=True, null=True)
#     token_expires_at = models.DateTimeField(blank=True, null=True)
#     token_temp = models.TextField(blank=True, null=True)
#     encrypted_token = models.TextField(blank=True, null=True)
#     encrypted_token_iv = models.TextField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'linkedin_connections'


class Logins(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    ip_address = models.CharField(blank=True, null=True)
    user_agent = models.CharField(blank=True, null=True)
    device_id = models.CharField(blank=True, null=True)
    data = models.TextField(blank=True, null=True)  # This field type is a guess.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'logins'


# class LogoImages(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     organization = models.OneToOneField('Organizations', models.DO_NOTHING, blank=True, null=True)
#     logo_id = models.CharField(blank=True, null=True)
#     logo_filename = models.CharField(blank=True, null=True)
#     logo_size = models.CharField(blank=True, null=True)
#     logo_content_type = models.CharField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'logo_images'


class MarketingPages(models.Model):
    id = models.BigAutoField(primary_key=True)
    type = models.CharField(blank=True, null=True)
    header = models.CharField(blank=True, null=True)
    sub_header = models.CharField(blank=True, null=True)
    hero_image = models.CharField(blank=True, null=True)
    button_1 = models.CharField(blank=True, null=True)
    button_1_text = models.CharField(blank=True, null=True)
    button_2 = models.CharField(blank=True, null=True)
    button_2_text = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'marketing_pages'


# class Messages(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     chat = models.ForeignKey(Chats, models.DO_NOTHING, blank=True, null=True)
#     user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
#     message = models.TextField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()
#     is_read = models.BooleanField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'messages'


class MultiWeeks(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_title = models.CharField(blank=True, null=True)
    project_description = models.TextField(blank=True, null=True)
    volunteer_chars = models.TextField(blank=True, null=True)
    project_challenge = models.TextField(blank=True, null=True)
    volunteer_delivery = models.TextField(blank=True, null=True)
    application_date = models.DateTimeField(blank=True, null=True)
    state = models.TextField()
    activity_type = models.ForeignKey(ActivityTypes, models.DO_NOTHING, blank=True, null=True)
    activity_location = models.ForeignKey(ActivityLocations, models.DO_NOTHING, blank=True, null=True)
    partner_organization = models.ForeignKey('PartnerOrganizations', models.DO_NOTHING, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    engagement_type = models.CharField()
    duration = models.CharField()
    event_date = models.DateTimeField(blank=True, null=True)
    start_time = models.CharField(blank=True, null=True)
    end_time = models.CharField(blank=True, null=True)
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    completion_survey = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'multi_weeks'


class NonprofitRatings(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_inquiry = models.ForeignKey('ProjectInquiries', models.DO_NOTHING, blank=True, null=True)
    recommend = models.BooleanField()
    anonymous = models.BooleanField()
    review = models.TextField(blank=True, null=True)
    score = models.IntegerField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    advice = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'nonprofit_ratings'


class Notes(models.Model):
    notable_type = models.CharField(max_length=255, blank=True, null=True)
    notable_id = models.IntegerField(blank=True, null=True)
    text = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    admin_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'notes'


class Notices(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_id = models.BigIntegerField()
    notifiable_type = models.CharField(blank=True, null=True)
    notifiable_id = models.BigIntegerField(blank=True, null=True)
    event = models.CharField()
    read = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    from_user_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'notices'


class Notifications(models.Model):
    kind = models.TextField(blank=True, null=True)
    scheduled_for = models.DateTimeField()
    enqueued_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    notifiable_type = models.CharField(max_length=255, blank=True, null=True)
    notifiable_id = models.IntegerField(blank=True, null=True)
    perform_deliveries = models.BooleanField(blank=True, null=True)
    processed = models.DateTimeField(blank=True, null=True)
    dropped = models.DateTimeField(blank=True, null=True)
    delivered = models.DateTimeField(blank=True, null=True)
    bounce = models.DateTimeField(blank=True, null=True)
    open = models.DateTimeField(blank=True, null=True)
    spamreport = models.DateTimeField(blank=True, null=True)
    external_message_id = models.TextField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    skip_delivery = models.TextField(blank=True, null=True)
    message_id = models.TextField(blank=True, null=True)
    email = models.TextField(blank=True, null=True)
    metadata = models.JSONField(blank=True, null=True)
    bounce_reason = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'notifications'


class OauthAccessGrants(models.Model):
    resource_owner_id = models.IntegerField()
    application_id = models.IntegerField()
    token = models.CharField(unique=True)
    expires_in = models.IntegerField()
    redirect_uri = models.TextField()
    created_at = models.DateTimeField()
    revoked_at = models.DateTimeField(blank=True, null=True)
    scopes = models.CharField(blank=True, null=True)
    signed_out_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'oauth_access_grants'


class OauthAccessTokens(models.Model):
    resource_owner_id = models.IntegerField(blank=True, null=True)
    application_id = models.IntegerField(blank=True, null=True)
    token = models.CharField(unique=True)
    refresh_token = models.CharField(unique=True, blank=True, null=True)
    expires_in = models.IntegerField(blank=True, null=True)
    revoked_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    scopes = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'oauth_access_tokens'


class OauthApplications(models.Model):
    name = models.CharField()
    uid = models.CharField(unique=True)
    secret = models.CharField()
    redirect_uri = models.TextField()
    scopes = models.CharField()
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    sign_out_uri = models.TextField()
    owner_id = models.IntegerField(blank=True, null=True)
    owner_type = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'oauth_applications'


# class OffPlatformEvents(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     title = models.CharField(blank=True, null=True)
#     program_type = models.CharField(blank=True, null=True)
#     description = models.TextField(blank=True, null=True)
#     vol_value = models.DecimalField(max_digits=65535, decimal_places=65535, blank=True, null=True)
#     npo_value = models.DecimalField(max_digits=65535, decimal_places=65535, blank=True, null=True)
#     end_date = models.DateTimeField(blank=True, null=True)
#     start_date = models.DateTimeField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()
#     npo_hours = models.IntegerField(blank=True, null=True)
#     vol_hours = models.IntegerField(blank=True, null=True)
#     project_category_ids = models.TextField(blank=True, null=True)  # This field type is a guess.

#     class Meta:
#         managed = False
#         db_table = 'off_platform_events'


class OffPlatformEventsProjectCategories(models.Model):
    off_platform_event = models.ForeignKey(OffPlatformEvents, models.DO_NOTHING, blank=True, null=True)
    project_category = models.ForeignKey('ProjectCategories', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'off_platform_events_project_categories'
        unique_together = (('off_platform_event', 'project_category'),)


class OnboardingTabs(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(blank=True, null=True)
    header = models.CharField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    resources = models.TextField(blank=True, null=True)
    user_type = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    logo_id = models.CharField(blank=True, null=True)
    logo_filename = models.CharField(blank=True, null=True)
    logo_size = models.CharField(blank=True, null=True)
    logo_content_type = models.CharField(blank=True, null=True)
    icon_id = models.CharField(blank=True, null=True)
    icon_filename = models.CharField(blank=True, null=True)
    icon_size = models.CharField(blank=True, null=True)
    icon_content_type = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'onboarding_tabs'


class OrganizationJoins(models.Model):
    id = models.BigAutoField(primary_key=True)
    organization = models.ForeignKey('Organizations', models.DO_NOTHING, blank=True, null=True)
    organizable_type = models.CharField(blank=True, null=True)
    organizable_id = models.BigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'organization_joins'
        unique_together = (('organization', 'organizable_id', 'organizable_type'),)


# class Organizations(models.Model):
#     name = models.TextField(blank=True, null=True)
#     website = models.TextField(blank=True, null=True)
#     issue_area = models.TextField(blank=True, null=True)
#     mission = models.TextField(blank=True, null=True)
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)
#     identification_number = models.TextField(blank=True, null=True)
#     projects_completed_count = models.IntegerField()
#     sponsor_id = models.IntegerField(blank=True, null=True)
#     external_identification_confirmation = models.BooleanField(blank=True, null=True)
#     state = models.TextField()
#     user_id = models.IntegerField()
#     controversial = models.BooleanField()
#     identification_authority = models.TextField(blank=True, null=True)
#     created_by = models.CharField(blank=True, null=True)
#     is_business = models.BooleanField(blank=True, null=True)
#     team_size = models.CharField(blank=True, null=True)
#     avg_yearly_revenue = models.CharField(blank=True, null=True)
#     benefit_reason = models.TextField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'organizations'
#         unique_together = (('identification_number', 'identification_authority'),)


class PartnerOrganizationOrganizations(models.Model):
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    partner_organization_id = models.IntegerField(blank=True, null=True)
    organization_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'partner_organization_organizations'


# class PartnerOrganizationUser(models.Model):
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)
#     user_id = models.IntegerField()
#     partner_organization_id = models.IntegerField()
#     uid = models.TextField(blank=True, null=True)
#     agreed_at_tos = models.DateTimeField(blank=True, null=True)
#     approved = models.BooleanField()
#     admin = models.BooleanField()
#     master_admin = models.BooleanField(blank=True, null=True)
#     is_employee = models.BooleanField(blank=True, null=True)
#     engagement = models.JSONField(blank=True, null=True)

#     class Meta:
#         managed = True
#         db_table = 'partner_organization_users'
#         unique_together = (('partner_organization_id', 'user_id'),)


# class PartnerOrganizations(models.Model):
#     name = models.TextField()
#     slug = models.TextField(unique=True)
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)
#     description = models.TextField()
#     site_url = models.TextField()
#     image_id = models.TextField(blank=True, null=True)
#     image_filename = models.TextField(blank=True, null=True)
#     image_size = models.IntegerField(blank=True, null=True)
#     image_content_type = models.TextField(blank=True, null=True)
#     logo_id = models.TextField(blank=True, null=True)
#     logo_filename = models.TextField(blank=True, null=True)
#     logo_size = models.IntegerField(blank=True, null=True)
#     logo_content_type = models.TextField(blank=True, null=True)
#     relationship = models.TextField()
#     terms = models.TextField(blank=True, null=True)
#     saml_certificate = models.TextField(blank=True, null=True)
#     saml_sign_in_uri = models.TextField(blank=True, null=True)
#     admin_id = models.IntegerField(blank=True, null=True)
#     enabled = models.BooleanField()
#     email_domain = models.TextField(blank=True, null=True)
#     signing_enabled = models.BooleanField(blank=True, null=True)
#     show_info_text = models.BooleanField(blank=True, null=True)
#     disable_email_confirmation = models.BooleanField(blank=True, null=True)
#     us_only = models.BooleanField(blank=True, null=True)
#     name_affix = models.JSONField(blank=True, null=True)
#     partner_terms = models.CharField(blank=True, null=True)
#     premium = models.BooleanField(blank=True, null=True)
#     emails = models.TextField(blank=True, null=True)  # This field type is a guess.
#     settings = models.JSONField(blank=True, null=True)
#     alt_slug = models.CharField(blank=True, null=True)
#     signature_method = models.CharField(blank=True, null=True)
#     custom_css = models.TextField(blank=True, null=True)
#     homepage_title = models.CharField(blank=True, null=True)
#     extra_content = models.TextField(blank=True, null=True)
#     sb_enabled = models.BooleanField(blank=True, null=True)
#     is_password_enabled = models.BooleanField(blank=True, null=True)
#     ru_enabled = models.BooleanField(blank=True, null=True)
#     npo_terms = models.TextField(blank=True, null=True)
#     dashboard_logo_id = models.IntegerField(blank=True, null=True)
#     homepage_logo_id = models.IntegerField(blank=True, null=True)
#     hotjar_code = models.CharField(blank=True, null=True)
#     opportunity_default = models.BooleanField(blank=True, null=True)
#     exclusion_period = models.IntegerField(blank=True, null=True)
#     experience_language = models.TextField(blank=True, null=True)
#     welcome_links = models.TextField(blank=True, null=True)  # This field type is a guess.
#     is_partner = models.BooleanField(blank=True, null=True)
#     partner_type = models.CharField(blank=True, null=True)
#     smb_homepage = models.BooleanField(blank=True, null=True)
#     pr_emails = models.BooleanField(blank=True, null=True)
#     mpr_emails = models.BooleanField(blank=True, null=True)
#     is_event_client = models.BooleanField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'partner_organizations'


class ProbonoMarathons(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_title = models.CharField(blank=True, null=True)
    project_description = models.TextField(blank=True, null=True)
    event_date = models.DateTimeField(blank=True, null=True)
    start_time = models.CharField(blank=True, null=True)
    end_time = models.CharField(blank=True, null=True)
    application_deadline = models.DateTimeField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    location = models.CharField(blank=True, null=True)
    volunteer_chars = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    activity_location = models.ForeignKey(ActivityLocations, models.DO_NOTHING, blank=True, null=True)
    activity_type = models.ForeignKey(ActivityTypes, models.DO_NOTHING, blank=True, null=True)
    state = models.TextField()
    can_be_recommended = models.BooleanField(blank=True, null=True)
    partner_organization_id = models.IntegerField(blank=True, null=True)
    engagement_type = models.CharField()
    duration = models.CharField()
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    completion_survey = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'probono_marathons'


# class ProfileImages(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     user = models.OneToOneField('Users', models.DO_NOTHING, blank=True, null=True)
#     avatar_id = models.CharField(blank=True, null=True)
#     avatar_filename = models.CharField(blank=True, null=True)
#     avatar_size = models.CharField(blank=True, null=True)
#     avatar_content_type = models.CharField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'profile_images'


class ProgramManagerLinks(models.Model):
    id = models.BigAutoField(primary_key=True)
    admin = models.ForeignKey(Admins, models.DO_NOTHING, blank=True, null=True)
    manageable_type = models.CharField(blank=True, null=True)
    manageable_id = models.BigIntegerField(blank=True, null=True)
    owner = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'program_manager_links'
        unique_together = (('admin', 'manageable_id', 'manageable_type'),)


# class ProjectCategories(models.Model):
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)
#     group_slug = models.TextField()
#     enabled = models.BooleanField()
#     international = models.BooleanField()
#     name = models.TextField()
#     slug = models.TextField()
#     hourly_rate = models.IntegerField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'project_categories'


# class ProjectImages(models.Model):
#     organization_id = models.IntegerField(blank=True, null=True)
#     file_id = models.TextField(unique=True, blank=True, null=True)
#     file_filename = models.TextField(blank=True, null=True)
#     file_size = models.IntegerField(blank=True, null=True)
#     file_content_type = models.TextField(blank=True, null=True)
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'project_images'


# class ProjectInquiries(models.Model):
#     user_id = models.IntegerField(blank=True, null=True)
#     project_id = models.IntegerField(blank=True, null=True)
#     qualifications = models.TextField(blank=True, null=True)
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)
#     state = models.TextField()
#     time_slots = models.TextField(blank=True, null=True)  # This field type is a guess.
#     scheduled_for = models.DateTimeField(blank=True, null=True)
#     decision_deadline = models.DateTimeField(blank=True, null=True)
#     conference_line_id = models.IntegerField(blank=True, null=True)
#     hours = models.IntegerField(blank=True, null=True)
#     pbc_rating = models.IntegerField(blank=True, null=True)
#     npo_rating = models.IntegerField(blank=True, null=True)
#     satisfaction_rating = models.IntegerField(blank=True, null=True)
#     pbc_review = models.TextField(blank=True, null=True)
#     archived = models.BooleanField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'project_inquiries'
#         unique_together = (('user_id', 'project_id'),)


class ProjectInvites(models.Model):
    user_id = models.IntegerField(blank=True, null=True)
    project_inquiry_id = models.IntegerField(blank=True, null=True)
    state = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    from_user_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'project_invites'


class ProjectMessages(models.Model):
    id = models.BigAutoField(primary_key=True)
    from_user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    to_user = models.ForeignKey('Users', models.DO_NOTHING, related_name='projectmessages_to_user_set', blank=True, null=True)
    project_inquiry = models.ForeignKey(ProjectInquiries, models.DO_NOTHING, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    read = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    project = models.ForeignKey('Projects', models.DO_NOTHING, blank=True, null=True)
    deleted_by = models.TextField(blank=True, null=True)  # This field type is a guess.

    class Meta:
        managed = False
        db_table = 'project_messages'


class ProjectRecommendations(models.Model):
    project_id = models.IntegerField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    reason = models.TextField(blank=True, null=True)
    context = models.TextField(blank=True, null=True)
    recommendation_group_id = models.BigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'project_recommendations'
        unique_together = (('user_id', 'project_id'),)


class ProjectTemplates(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(blank=True, null=True)
    project_category_id = models.IntegerField(blank=True, null=True)
    needs_accomplish = models.TextField(blank=True, null=True)
    needs_support = models.TextField(blank=True, null=True)
    needs_value = models.TextField(blank=True, null=True)
    timeline = models.IntegerField(blank=True, null=True)
    is_archived = models.BooleanField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    sponsor = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'project_templates'


# class Projects(models.Model):
#     organization_id = models.IntegerField(blank=True, null=True)
#     description = models.TextField(blank=True, null=True)
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)
#     state = models.TextField()
#     user_id = models.IntegerField(blank=True, null=True)
#     needs_accomplish = models.TextField(blank=True, null=True)
#     needs_support = models.TextField(blank=True, null=True)
#     needs_value = models.TextField(blank=True, null=True)
#     campaign_id = models.IntegerField(blank=True, null=True)
#     image_id = models.IntegerField(blank=True, null=True)
#     project_inquiries_count = models.IntegerField()
#     admin_id = models.IntegerField(blank=True, null=True)
#     project_group = models.TextField(blank=True, null=True)
#     project_category_id = models.IntegerField()
#     local_only = models.BooleanField()
#     success_story = models.TextField(blank=True, null=True)
#     partner_organization_id = models.BigIntegerField(blank=True, null=True)
#     match_job_id = models.TextField(blank=True, null=True)
#     satisfaction_rating = models.IntegerField(blank=True, null=True)
#     agreed_at_community = models.DateTimeField(blank=True, null=True)
#     timeline = models.IntegerField()
#     publish_externally = models.BooleanField(blank=True, null=True)
#     enable_success_story = models.BooleanField()
#     is_archived = models.BooleanField(blank=True, null=True)
#     share_metadata = models.JSONField(blank=True, null=True)
#     project_template_id = models.IntegerField(blank=True, null=True)
#     location = models.CharField(blank=True, null=True)
#     searchable = models.TextField(blank=True, null=True)  # This field type is a guess.
#     is_visible = models.BooleanField(blank=True, null=True)
#     linkedin_id = models.CharField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'projects'


class RecommendationGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_id = models.BigIntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'recommendation_groups'


class RecruiterRatings(models.Model):
    id = models.BigAutoField(primary_key=True)
    activity_inquiry = models.ForeignKey(ActivityInquiries, models.DO_NOTHING, blank=True, null=True)
    recommend = models.BooleanField()
    anonymous = models.BooleanField()
    review = models.TextField(blank=True, null=True)
    score = models.IntegerField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'recruiter_ratings'


class RegistrationRejections(models.Model):
    ip = models.TextField(blank=True, null=True)
    data = models.JSONField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'registration_rejections'


class Resources(models.Model):
    title = models.TextField()
    body = models.TextField(blank=True, null=True)
    website = models.TextField(blank=True, null=True)
    weight = models.IntegerField()
    image_id = models.TextField(blank=True, null=True)
    image_filename = models.TextField(blank=True, null=True)
    image_size = models.IntegerField(blank=True, null=True)
    image_content_type = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'resources'


class RoleJoins(models.Model):
    id = models.BigAutoField(primary_key=True)
    role = models.ForeignKey('Roles', models.DO_NOTHING, blank=True, null=True)
    rolizable_type = models.CharField(blank=True, null=True)
    rolizable_id = models.BigIntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'role_joins'


class Roles(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'roles'


class SamlAccounts(models.Model):
    id = models.BigAutoField(primary_key=True)
    email = models.CharField(blank=True, null=True)
    first_name = models.CharField(blank=True, null=True)
    last_name = models.CharField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'saml_accounts'


class SchemaMigrations(models.Model):
    version = models.CharField(unique=True, max_length=255)

    class Meta:
        managed = False
        db_table = 'schema_migrations'


class Scopeathons(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_title = models.CharField(blank=True, null=True)
    project_description = models.TextField(blank=True, null=True)
    event_date = models.DateTimeField(blank=True, null=True)
    start_time = models.CharField(blank=True, null=True)
    end_time = models.CharField(blank=True, null=True)
    application_deadline = models.DateTimeField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    location = models.CharField(blank=True, null=True)
    volunteer_chars = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    activity_location = models.ForeignKey(ActivityLocations, models.DO_NOTHING, blank=True, null=True)
    activity_type = models.ForeignKey(ActivityTypes, models.DO_NOTHING, blank=True, null=True)
    state = models.TextField()
    partner_organization_id = models.IntegerField(blank=True, null=True)
    engagement_type = models.CharField()
    duration = models.CharField()
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    completion_survey = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'scopeathons'


class SecurityRoles(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(blank=True, null=True)
    permissions = models.TextField(blank=True, null=True)  # This field type is a guess.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'security_roles'


# class SessionImages(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     session_id = models.BigIntegerField(blank=True, null=True)
#     image_id = models.CharField(blank=True, null=True)
#     image_filename = models.CharField(blank=True, null=True)
#     image_size = models.CharField(blank=True, null=True)
#     image_content_type = models.CharField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()

#     class Meta:
#         managed = False
#         db_table = 'session_images'


# class SessionInquiries(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     session = models.ForeignKey('Sessions', models.DO_NOTHING)
#     user = models.ForeignKey('Users', models.DO_NOTHING)
#     interest = models.TextField(blank=True, null=True)
#     time_slots = models.TextField(blank=True, null=True)  # This field type is a guess.
#     state = models.TextField(blank=True, null=True)
#     scheduled_for = models.DateTimeField(blank=True, null=True)
#     conference_line_id = models.IntegerField(blank=True, null=True)
#     created_at = models.DateTimeField()
#     updated_at = models.DateTimeField()
#     decision_deadline = models.DateTimeField(blank=True, null=True)
#     archived = models.BooleanField(blank=True, null=True)
#     reason = models.CharField(blank=True, null=True)
#     npo_note = models.CharField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'session_inquiries'


# class Sessions(models.Model):
#     created_at = models.DateTimeField(blank=True, null=True)
#     updated_at = models.DateTimeField(blank=True, null=True)
#     state = models.TextField()
#     description = models.TextField(blank=True, null=True)
#     consultant_id = models.IntegerField(blank=True, null=True)
#     nonprofit_id = models.IntegerField()
#     scheduled_for = models.DateTimeField(blank=True, null=True)
#     time_slots = models.TextField(blank=True, null=True)  # This field type is a guess.
#     organization_id = models.IntegerField()
#     conference_line_id = models.IntegerField(blank=True, null=True)
#     project_category_id = models.IntegerField(blank=True, null=True)
#     partner_organization_id = models.BigIntegerField(blank=True, null=True)
#     archived = models.BooleanField(blank=True, null=True)
#     is_business = models.BooleanField(blank=True, null=True)
#     searchable = models.TextField(blank=True, null=True)  # This field type is a guess.
#     interest = models.TextField(blank=True, null=True)
#     advice_type = models.CharField(blank=True, null=True)
#     session_inquiries_count = models.IntegerField()
#     linkedin_id = models.CharField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'sessions'


class Settings(models.Model):
    id = models.BigAutoField(primary_key=True)
    var = models.CharField()
    value = models.TextField(blank=True, null=True)
    thing_id = models.IntegerField(blank=True, null=True)
    thing_type = models.CharField(max_length=30, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'settings'
        unique_together = (('thing_type', 'thing_id', 'var'),)


class SiteIdentities(models.Model):
    id = models.BigAutoField(primary_key=True)
    password_digest = models.CharField(blank=True, null=True)
    partner_organization = models.ForeignKey(PartnerOrganizations, models.DO_NOTHING, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'site_identities'


class SpeedConsultings(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_title = models.CharField(blank=True, null=True)
    project_description = models.TextField(blank=True, null=True)
    event_date = models.DateTimeField(blank=True, null=True)
    start_time = models.CharField(blank=True, null=True)
    end_time = models.CharField(blank=True, null=True)
    application_deadline = models.DateTimeField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    location = models.CharField(blank=True, null=True)
    volunteer_chars = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    activity_location = models.ForeignKey(ActivityLocations, models.DO_NOTHING, blank=True, null=True)
    activity_type = models.ForeignKey(ActivityTypes, models.DO_NOTHING, blank=True, null=True)
    state = models.TextField()
    can_be_recommended = models.BooleanField(blank=True, null=True)
    partner_organization_id = models.IntegerField(blank=True, null=True)
    engagement_type = models.CharField()
    duration = models.CharField()
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)
    completion_survey = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'speed_consultings'


class SurveyResponses(models.Model):
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    survey_kind = models.TextField()
    question_kind = models.TextField()
    question_index = models.IntegerField()
    question_prompt = models.TextField()
    question_configuration = models.JSONField(blank=True, null=True)
    response = models.TextField(blank=True, null=True)
    item_id = models.IntegerField()
    item_type = models.TextField()
    survey_response_id = models.IntegerField(blank=True, null=True)
    slug = models.TextField(blank=True, null=True)
    reference_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'survey_responses'


# class Taggings(models.Model):
#     tag_id = models.IntegerField(blank=True, null=True)
#     taggable_id = models.IntegerField(blank=True, null=True)
#     taggable_type = models.CharField(max_length=255, blank=True, null=True)
#     tagger_id = models.IntegerField(blank=True, null=True)
#     tagger_type = models.CharField(max_length=255, blank=True, null=True)
#     context = models.CharField(max_length=128, blank=True, null=True)
#     created_at = models.DateTimeField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'taggings'
#         unique_together = (('tag_id', 'taggable_id', 'taggable_type', 'context', 'tagger_id', 'tagger_type'),)


# class Tags(models.Model):
#     name = models.CharField(unique=True, max_length=255, blank=True, null=True)
#     taggings_count = models.IntegerField(blank=True, null=True)
#     hidden = models.BooleanField(blank=True, null=True)

#     class Meta:
#         managed = False
#         db_table = 'tags'


class TeamActivities(models.Model):
    id = models.BigAutoField(primary_key=True)
    project_description = models.TextField(blank=True, null=True)
    volunteer_chars = models.TextField(blank=True, null=True)
    project_challenge = models.TextField(blank=True, null=True)
    volunteer_delivery = models.TextField(blank=True, null=True)
    application_date = models.DateTimeField(blank=True, null=True)
    activity_type = models.ForeignKey(ActivityTypes, models.DO_NOTHING, blank=True, null=True)
    activity_location = models.ForeignKey(ActivityLocations, models.DO_NOTHING, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    project_title = models.CharField(blank=True, null=True)
    state = models.TextField()
    partner_organization_id = models.IntegerField(blank=True, null=True)
    engagement_type = models.CharField()
    duration = models.CharField()
    event_date = models.DateTimeField(blank=True, null=True)
    start_time = models.CharField(blank=True, null=True)
    end_time = models.CharField(blank=True, null=True)
    start_date = models.DateTimeField(blank=True, null=True)
    end_date = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'team_activities'


class Users(models.Model):
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    linkedin_profile_url = models.TextField(blank=True, null=True)
    can_be_recommended_cached = models.BooleanField()
    inbound_source = models.TextField(blank=True, null=True)
    phone = models.TextField(blank=True, null=True)
    email = models.TextField(unique=True)
    email_confirmed_at = models.DateTimeField(blank=True, null=True)
    last_sign_in_time = models.DateTimeField(blank=True, null=True)
    last_sign_in_ip = models.TextField(blank=True, null=True)
    notification_settings = models.JSONField()
    location = models.JSONField()
    projects_completed_count = models.IntegerField()
    resume_url = models.TextField(blank=True, null=True)
    portfolio_url = models.TextField(blank=True, null=True)
    taproot_training = models.BooleanField()
    taproot_mvp = models.BooleanField()
    nonprofit = models.BooleanField()
    consultant = models.BooleanField()
    organization_id = models.IntegerField(blank=True, null=True)
    agreed_at_tos = models.DateTimeField(blank=True, null=True)
    geo = models.JSONField(blank=True, null=True)
    latitude = models.DecimalField(max_digits=65535, decimal_places=65535, blank=True, null=True)
    longitude = models.DecimalField(max_digits=65535, decimal_places=65535, blank=True, null=True)
    first_name = models.TextField(blank=True, null=True)
    last_name = models.TextField(blank=True, null=True)
    timezone_identifier = models.TextField(blank=True, null=True)
    location_country = models.TextField(blank=True, null=True)
    location_region = models.TextField(blank=True, null=True)
    location_city = models.TextField(blank=True, null=True)
    location_id = models.IntegerField(blank=True, null=True)
    location_ip = models.JSONField()
    timezone_offset = models.IntegerField()
    created_by = models.TextField(blank=True, null=True)
    recommendation_day = models.IntegerField(blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    availability = models.JSONField(blank=True, null=True)
    office = models.TextField(blank=True, null=True)
    programs = models.JSONField()
    redacted = models.BooleanField(blank=True, null=True)
    tracking_info = models.JSONField(blank=True, null=True)
    phone_country_code = models.TextField(blank=True, null=True)
    deactivated = models.BooleanField(blank=True, null=True)
    twitter_handle = models.CharField(blank=True, null=True)
    resume = models.TextField(blank=True, null=True)
    role = models.CharField(blank=True, null=True)
    share_metadata = models.JSONField(blank=True, null=True)
    facebook_profile_url = models.CharField(blank=True, null=True)
    first_time_user = models.BooleanField(blank=True, null=True)
    business = models.BooleanField(blank=True, null=True)
    skipped_confirmation = models.BooleanField(blank=True, null=True)
    profession = models.CharField(blank=True, null=True)
    partner_user = models.BooleanField(blank=True, null=True)
    issue_areas = models.TextField(blank=True, null=True)  # This field type is a guess.
    skipped_issue_area = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'


class Versions(models.Model):
    item_type = models.CharField()
    item_id = models.IntegerField()
    event = models.CharField()
    whodunnit = models.CharField(blank=True, null=True)
    object = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    object_changes = models.TextField(blank=True, null=True)
    reason = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'versions'


class WebinarAdverts(models.Model):
    id = models.BigAutoField(primary_key=True)
    subject = models.TextField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    url = models.TextField(blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    start_time = models.DateTimeField(blank=True, null=True)
    market_to = models.TextField(blank=True, null=True)  # This field type is a guess.
    end_time = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'webinar_adverts'
