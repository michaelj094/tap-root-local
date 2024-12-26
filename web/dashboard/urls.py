from django.urls import path
from project import views as project_views
from session import views as session_views

from . import views

app_name = "dashboard"

urlpatterns = [
    # Partials
    path("/applicant/accepted", views.partial_applicants_accepted, name="applicants_accepted"),
    path("/applicant/applied", views.partial_applicants_applied, name="applicants_applied"),
    path("/applicant/<int:id>/<str:type>/decline", views.partial_applicants_decline, name="decline_applicant"),
    path("/applicant/interviewing", views.partial_applicants_interviewing, name="applicants_interviewing"),
    path("/listings/<str:type>/<str:state>", views.partial_listings, name="partial_listings"),
    path("/inquiry/<int:id>/<str:type>/request-call-time", views.request_call_time, name="request_call_time"),

    path("", views.index, name="index"),
    path("/messages", views.list_messages, name="messages"),
    path("/applications", views.applications, name="applications"),
    path("/favorites", views.favorites, name="favorites"),
    path("/applications/<str:type>/<int:id>", views.show_application, name="show_application"),
    path("/unpublish/<str:type>/<int:id>", views.unpublish, name="unpublish"),
    path("/preferences", views.preferences, name="preferences"),
    path("/profile", views.profile, name="profile"),
    path("/partnerships", views.partnerships, name="partnerships"),
    path("/organization", views.organization_profile, name="organization_profile"),
    path("/applicants", views.applicants, name="applicants"),
    path("/refer-a-friend", views.refer_a_friend, name="refer_a_friend"),
    path("/account", views.account, name="account"),
    path("/create-session", session_views.create_or_edit_session, name="create_session"),
    path("/create-project", project_views.create_or_edit_project, name="create_project"),
    path("/submit-request", views.submit_request, name="submit_request"),
    path("/project/<int:id>/confirm", project_views.confirm_project, name="confirm_project"),
    path("/project/<int:id>/success", project_views.submitted, name="submitted"),
    path("/session/<int:id>/success", session_views.submitted, name="session_submitted"),
    path("/session/<int:id>/edit", session_views.create_or_edit_session, name="edit_session"),
    path("/project/<int:id>/edit", project_views.create_or_edit_project, name="edit_project"),
    path("/sessions", views.sessions, name="sessions"),
    path("/projects", views.projects, name="projects"),
    path("/projects/<int:id>", views.show_project, name="show_project"),
    path("/sessions/<int:id>", views.show_session, name="show_session"),
    path("/applicant/<str:type>/<int:id>", views.show_applicant, name="show_applicant"),
    path("/impact", views.impact, name="impact"),
    path("/under-review", views.under_review, name="under_review"),
]
