from django.urls import path
from . import views

app_name = "onboarding"

urlpatterns = [
    # Volunteers
    path("/volunteer/welcome", views.volunteer_welcome, name="volunteer_welcome"),
    path("/volunteer/strengths", views.volunteer_strengths, name="volunteer_strengths"),
    path("/volunteer/causes", views.volunteer_causes, name="volunteer_causes"),
    path("/volunteer/success", views.volunteer_success, name="volunteer_success"),
    # Small Business
    path("/small-business/profile", views.business_edit_organization, name="business_edit_organization"),
    path("/small-business/welcome", views.business_welcome, name="business_welcome"),
    path("/small-business/resources", views.business_resources, name="business_resources"),
    path("/small-business/programs", views.business_programs, name="business_programs"),
    path("/small-business/success", views.business_success, name="business_success"),
    # NPO
    path("/nonprofit/register", views.nonprofit_register, name="nonprofit_register"),
    path("/nonprofit/setup", views.nonprofit_setup, name="nonprofit_setup"),
    path("/nonprofit/welcome", views.nonprofit_welcome, name="nonprofit_welcome"),
    # to profile
    path("/nonprofit/resources", views.nonprofit_resources, name="nonprofit_resources"),
    path("/nonprofit/programs", views.nonprofit_programs, name="nonprofit_programs"),
    path("/nonprofit/success", views.nonprofit_success, name="nonprofit_success"),
    # Shared
    path("/preferences", views.preferences, name="preferences"),
    path("/volunteer/get-involved", views.volunteer_get_involved, name="volunteer_get_involved"),
    path("/volunteer/resources", views.volunteer_resources, name="volunteer_resources"),
    path("/profile", views.profile, name="profile"),
]
