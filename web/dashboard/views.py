from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponseForbidden, HttpResponseNotFound
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.contrib.contenttypes.models import ContentType
from mail.models import TransactionalSubscription
from django.conf import settings
from favorites.models import Favorite
from project.models import (
    Project,
    ProjectInquiry,
    ProjectInquiryState,
    ProjectState,
)
from session.models import (
    Session,
    SessionInquiry,
    SessionInquiryState,
    SessionState,
)
from user_profile.forms import UserProfileForm
from .decorators import email_verified_required
from .forms import EmailPreferencesForm
from organization.forms import OrganizationSetupForm
from user_profile.models import UserRole
from datetime import datetime
from django.utils import timezone
from session.conference_lines import ConferenceLineRegistry
from django.template.loader import render_to_string
from utils.mail import send_email
from django.core.paginator import Paginator
import pytz

@login_required
@email_verified_required
def index(request):
    state = request.GET.get("state")
    listings = []
    
    if state == "favorites":
        favorites = Favorite.objects.filter(user=request.user)

        project_ct = ContentType.objects.get_for_model(Project)
        session_ct = ContentType.objects.get_for_model(Session)

        for favorite in favorites:
            if favorite.content_type == project_ct or favorite.content_type == session_ct:
                from django.apps import apps
                model_class = apps.get_model(favorite.content_type.app_label, favorite.content_type.model)
                related_object = model_class.objects.get(id=favorite.object_id)
                listings.append(related_object.to_search_result(user_favorite=request.user))
    else:
        if state == "draft":
            project_state = ProjectState.DRAFT.value
            session_state = SessionState.DRAFT.value
        elif state == "published":
            project_state = ProjectState.PUBLISHED.value
            session_state = SessionState.PUBLISHED.value
        elif state == "completed":
            project_state = ProjectState.COMPLETED.value
            session_state = SessionState.COMPLETED.value
        elif state == "pending":
            project_state = ProjectState.APPLIED.value
            session_state = SessionState.APPLIED.value
        else:
            project_state = None
            session_state = None
            
        sessions = Session.objects.filter(user=request.user)
        projects = Project.objects.filter(user=request.user)
        
        if project_state is not None:
            projects = projects.filter(state=project_state)

        if session_state is not None:
            sessions = sessions.filter(state=session_state)
            
        projects = projects.exclude(state__in=[ProjectState.DEACTIVATED.value, ProjectState.ADMIN_CLOSE.value]).order_by('-created_at')[:10]
        sessions = sessions.exclude(state__in=[SessionState.ADMIN_CLOSE.value]).order_by('-created_at')[:10]

        for project in projects:
            listings.append(project.to_search_result())

        for session in sessions:
            listings.append(session.to_search_result())

    context = {
        "listings": listings,
        "state": state,
    }

    if request.user.user_profile.user_role in [UserRole.NON_PROFIT.value, UserRole.SMALL_BUSINESS.value]:
        return render(request, "dashboard/index.html", context)
    else:
        return render(request, "dashboard/volunteer/index.html", context)


@login_required
def favorites(request):
    listings = []
    favorites = Favorite.objects.filter(user=request.user)

    for favorite in favorites:
        if favorite.content_type == ContentType.objects.get_for_model(Project):
            project = Project.objects.get(id=favorite.object_id)
            listings.append(project)
        elif favorite.content_type == ContentType.objects.get_for_model(Session):
            session = Session.objects.get(id=favorite.object_id)
            listings.append(session)

    favorites = [item.to_search_result(user_favorite=request.user) for item in listings]

    context = {"favorites": favorites, "state": "favorites"}

    return render(request, "dashboard/favorites.html", context)


@login_required
def partnerships(request):
    session_inquiries = SessionInquiry.objects.filter(
        user=request.user, state=SessionInquiryState.STARTED.value
    )
    project_inquiries = ProjectInquiry.objects.filter(
        user=request.user, state=ProjectInquiryState.CONFIRMED.value
    )

    listings = []
    for inquiry in session_inquiries:
        listings.append(inquiry.session.to_search_result())

    for inquiry in project_inquiries:
        listings.append(inquiry.project.to_search_result())

    context = {
        "listings": listings,
    }

    return render(request, "dashboard/partnerships.html", context)


@login_required
def under_review(request):
    return render(request, "dashboard/under_review.html", {})


@login_required
def submit_request(request):
    return render(request, 'dashboard/submit_request.html')


@login_required
def projects(request):
    state = request.GET.get("state", None)
    projects = Project.objects.filter(user=request.user)

    if state == "draft":
        projects = projects.filter(state=ProjectState.DRAFT.value)
    elif state == "applied":
        projects = projects.filter(state=ProjectState.APPLIED.value)
    elif state == "published":
        projects = projects.filter(state=ProjectState.PUBLISHED.value)
    elif state == "completed":
        projects = projects.filter(state=ProjectState.COMPLETED.value)

    projects = projects.exclude(state=ProjectState.ADMIN_CLOSE.value)
    projects = projects.order_by('-created_at')
    listings = [project.to_search_result() for project in projects]

    paginator = Paginator(listings, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        "listings": page_obj,
        "state": state,
        "page_obj": page_obj,
    }

    return render(request, "dashboard/project/index.html", context)


@login_required
def applications(request):
    type = request.GET.get("type", None)

    project_inquiries = []
    session_inquiries = []

    if type != "session":
        project_inquiries = ProjectInquiry.objects.filter(user=request.user).exclude(state__in=[ProjectInquiryState.ADMIN_CLOSE.value])
    if type != "project":
        session_inquiries = SessionInquiry.objects.filter(user=request.user).exclude(state__in=[SessionInquiryState.ADMIN_CLOSED.value])

    projects = [inquiry.project for inquiry in project_inquiries]
    sessions = [inquiry.session for inquiry in session_inquiries]

    listings = [project.to_search_result() for project in projects]
    listings += [session.to_search_result() for session in sessions]

    # add inquiry state to each listing using the project_inquiries and session_inquiries
    for listing in listings:
        if listing['type'] == 'project':
            inquiry = project_inquiries.get(project=listing['id'], user=request.user)
            listing['inquiry_status'] = inquiry.state
            listing['inquiry_date'] = inquiry.created_at
            listing['inquiry_id'] = inquiry.id
        elif listing['type'] == 'session':
            inquiry = session_inquiries.get(session=listing['id'], user=request.user)
            listing['inquiry_status'] = inquiry.state
            listing['inquiry_date'] = inquiry.created_at
            listing['inquiry_id'] = inquiry.id

    listings.sort(key=lambda x: x['created_at'], reverse=True)

    paginator = Paginator(listings, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        "listings": page_obj,
        "page_obj": page_obj,
        "type": type,
    }

    return render(request, "dashboard/application/index.html", context)


@login_required
def unpublish(request, type, id):
    if type == 'project':
        model = get_object_or_404(Project, id=id)
        model.state = ProjectState.DRAFT.value
    elif type == 'session':
        model = get_object_or_404(Session, id=id)
        model.state = SessionState.DRAFT.value
    
    if model.user != request.user:
        return HttpResponseForbidden("You do not have access to this resource")
    
    model.save()
    
    return redirect(reverse("dashboard:index"))


@login_required
def show_application(request, type, id):
    if type == 'project':
        inquiry = get_object_or_404(ProjectInquiry, id=id)

        if inquiry.user != request.user:
            return HttpResponseForbidden("You do not have access to this resource")

        opportunity = inquiry.project.to_search_result()
    elif type == 'session':
        inquiry = get_object_or_404(SessionInquiry, id=id)

        if inquiry.user != request.user:
            return HttpResponseForbidden("You do not have access to this resource")

        opportunity = inquiry.session.to_search_result()

    has_open = ConferenceLineRegistry.open_line_exists(request.user.user_profile.phone_country_code, datetime.now())

    context = {
        "inquiry": inquiry,
        "opportunity": opportunity,
        "type": type,
        "has_open": has_open,
    }

    return render(request, "dashboard/application/show.html", context)


@login_required
def sessions(request):
    state = request.GET.get("state", None)

    sessions = Session.objects.filter(organization__user=request.user)

    if state == "draft":
        sessions = sessions.filter(state=SessionState.DRAFT.value)
    elif state == "applied":
        sessions = sessions.filter(state=SessionState.APPLIED.value)
    elif state == "published":
        sessions = sessions.filter(state=SessionState.PUBLISHED.value)
    elif state == "completed":
        sessions = sessions.filter(state=SessionState.COMPLETED.value)

    sessions = sessions.exclude(state=SessionState.ADMIN_CLOSE.value)
    sessions = sessions.order_by('-created_at')

    listings = [session.to_search_result() for session in sessions]

    paginator = Paginator(listings, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        "listings": page_obj,
        "state": state,
        "page_obj": page_obj,
    }

    return render(request, "dashboard/session/index.html", context)


@login_required
def show_applicant(request, type, id):
    if type == "session":
        from session.forms import ScheduleForm
        inquiry = get_object_or_404(SessionInquiry, id=id)
        if inquiry.session.organization.user != request.user:
            return HttpResponseForbidden("You do not have access to this resource")
    elif type == "project":
        from session.forms import ProjectScheduleForm
        inquiry = get_object_or_404(ProjectInquiry, id=id)
        if inquiry.project.user != request.user:
            return HttpResponseForbidden("You do not have access to this resource")
    else:
        return Http404()

    FormClass = ScheduleForm if type == "session" else ProjectScheduleForm

    if request.method == "POST":
        form = FormClass(request.POST, instance=inquiry)
        if form.is_valid():
            inquiry = form.save(commit=False)
            
            # Set the scheduled_for date if provided
            scheduled_for_str = request.POST.get('scheduled_for')
            print(f"scheduled_for_str: {scheduled_for_str}")
            if scheduled_for_str:
                try:
                    scheduled_for_datetime = datetime.strptime(scheduled_for_str, '%Y-%m-%d %H:%M:%S%z')
                    
                    # Convert to UTC
                    utc_datetime = scheduled_for_datetime.astimezone(pytz.UTC)
                    
                    # Convert to naive datetime
                    naive_utc_datetime = utc_datetime.replace(tzinfo=None)
                    
                    # Save naive datetime to the database
                    inquiry.scheduled_for = naive_utc_datetime
                except ValueError:
                    messages.error(request, "Invalid date format provided")
                    return redirect(request.path)

            # Update state to matched
            if type == "session":
                inquiry.state = SessionInquiryState.MATCHED.value
            elif type == "project":
                inquiry.state = ProjectInquiryState.ACCEPTED.value
                
            inquiry.save()

            # TODO: Send email to volunteer

            messages.success(request, "Volunteer has been scheduled and accepted")
            return redirect(reverse("dashboard:show_applicant", args=[type, id]))
    else:
        form = FormClass(instance=inquiry)

    has_open = ConferenceLineRegistry.open_line_exists(
        request.user.user_profile.phone_country_code, 
        datetime.now()
    )

    context = {
        "type": type,
        "inquiry": inquiry,
        "form": form,
        "has_open": has_open,
    }

    return render(request, "dashboard/applicant/show.html", context)


@login_required
def show_project(request, id):
    project = get_object_or_404(Project, id=id)

    if project.user != request.user:
        return HttpResponseForbidden("You do not have access to this resource")

    project_inquiries = ProjectInquiry.objects.filter(
        project=project, state=ProjectInquiryState.APPLIED.value
    )

    context = {
        "project": project,
        "project_inquiries": project_inquiries,
        "applied_count": ProjectInquiry.objects.filter(
            project=project, state=ProjectInquiryState.APPLIED.value
        ).count(),
        "matched_count": ProjectInquiry.objects.filter(
            project=project, state=ProjectInquiryState.CONFIRMED.value
        ).count(),
        "accepted_count": ProjectInquiry.objects.filter(
            project=project, state=ProjectInquiryState.ACCEPTED.value
        ).count(),
    }

    return render(request, "dashboard/project/show.html", context)


@login_required
def show_session(request, id):
    session = get_object_or_404(Session, id=id)

    if session.organization.user != request.user:
        return HttpResponseForbidden("You do not have access to this resource")

    context = {"session": session}

    return render(request, "dashboard/session/show.html", context)


@login_required
def partial_applicants_accepted(request):
    return render(request, "dashboard/partials/applicants.html", {})


@login_required
def partial_applicants_decline(request, id, type):
    if type == "project":
        inquiry = get_object_or_404(ProjectInquiry, id=id)

        if inquiry.project.user != request.user:
            return HttpResponseForbidden("You do not have access to this resource")
        
        inquiry.state = ProjectInquiryState.REJECTED.value
    elif type == "session":
        inquiry = get_object_or_404(SessionInquiry, id=id)

        if inquiry.session.organization.user != request.user:
            return HttpResponseForbidden("You do not have access to this resource")

        inquiry.state = SessionInquiryState.REJECTED.value

    messages.success(request, "Applicant declined")

    inquiry.save()

    html_content = render_to_string("mail/volunteer_declined.html", {
        "organization_name": inquiry.project.organization.name if type == "project" else inquiry.session.organization.name,
        "project_description": inquiry.project.description if type == "project" else inquiry.session.description,
    })
    send_email(inquiry.user.email, "Your Taproot application has been declined", html_content)

    return redirect(reverse("dashboard:applicants"))


@login_required
def partial_applicants_applied(request):
    return render(request, "dashboard/partials/applicants.html", {})


@login_required
def partial_applicants_interviewing(request):
    return render(request, "dashboard/partials/applicants.html", {})


@login_required
def request_call_time(request, id, type):
    inquiry = get_object_or_404(ProjectInquiry if type == "project" else SessionInquiry, id=id)

    if type == "project" and (inquiry.project.user != request.user or inquiry.user != request.user):
        return HttpResponseForbidden("You do not have access to this resource")
    elif type == "session" and (inquiry.session.organization.user != request.user or inquiry.user != request.user):
        return HttpResponseForbidden("You do not have access to this resource")

    if request.user == inquiry.user:
        new_state = ProjectInquiryState.PBC_RESCHEDULED.value if type == "project" else SessionInquiryState.PBC_RESCHEDULED.value
        inquiry.decision_deadline = None
    else:
        new_state = ProjectInquiryState.NPO_RESCHEDULED.value if type == "project" else SessionInquiryState.NPO_RESCHEDULED.value
        inquiry.decision_deadline = timezone.now() + timezone.timedelta(days=3)

        html_content = render_to_string("mail/npo_rescheduled.html", {
            "type": type,
            "organization_name": inquiry.project.organization.name if type == "project" else inquiry.session.organization.name,
        })
        send_email(inquiry.user.email, "Your Taproot application needs to be rescheduled", html_content)

    inquiry.state = new_state
    inquiry.save()

    messages.success(request, "A new call time has been requested")

    return redirect(reverse("dashboard:show"))


@login_required
def partial_listings(request, type=None, state="published"):
    results = []

    if type == "project" or not type:
        projects = Project.objects.filter(state=state, user=request.user)[:9]

        for project in projects:
            applicant_count = ProjectInquiry.objects.filter(project=project).count()

            results.append(
                {
                    "type": "project",
                    "id": project.pk,
                    "date": project.created_at,
                    "state": ProjectState(project.state).name,
                    "description": project.description,
                    "location": project.location,
                    "applicant_count": applicant_count,
                }
            )
    
    if type == "session" or not type:
        sessions = Session.objects.filter(state=state, user=request.user)[:9]

        for session in sessions:
            session_count = SessionInquiry.objects.filter(session=session).count()

            results.append(
                {
                    "type": "session",
                    "id": session.pk,
                    "date": session.created_at,
                    "state": SessionState(session.state).name,
                    "description": session.description,
                    "location": "",
                    "applicant_count": session_count,
                }
            )

    context = {"listings": results, "type": type, "state": state}

    return render(request, "dashboard/partials/listings.html", context)


@login_required
def applicants(request):
    state = request.GET.get("state", None)
    
    if state == "project" or not state:
        listings = ProjectInquiry.objects.filter(project__user=request.user).exclude(state__in=[ProjectInquiryState.DRAFT.value, ProjectInquiryState.ADMIN_CLOSE.value]).order_by('-created_at')
    elif state == "session":
        listings = SessionInquiry.objects.filter(session__user=request.user).exclude(state__in=[SessionInquiryState.DRAFT.value, SessionInquiryState.ADMIN_CLOSED.value]).order_by('-created_at')
    
    paginator = Paginator(listings, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        "listings": page_obj,
        "page_obj": page_obj,
        "state": state,
    }

    return render(request, "dashboard/applicant/index.html", context)


@login_required
def list_messages(request):
    from message.models import Chat

    # project_inquiry_ct = ContentType.objects.get(app_label='your_app_name', model='projectinquiry')
    # project_inquiry_chats = Chats.objects.filter(chattable_type=project_inquiry_ct)

    chats = Chat.objects.filter(users=request.user)

    context = {"chats": chats}

    return render(request, "dashboard/messages.html", context)


@login_required
def impact(request):
    listings = []
    completed_session_inquiries = SessionInquiry.objects.filter(session__user=request.user, state=SessionInquiryState.COMPLETED.value)
    completed_project_inquiries = ProjectInquiry.objects.filter(project__user=request.user, state=ProjectInquiryState.ACCEPTED.value)

    for inquiry in completed_session_inquiries:
        listings.append(inquiry.session.to_search_result())

    for inquiry in completed_project_inquiries:
        listings.append(inquiry.project.to_search_result())

    listings.sort(key=lambda x: x['created_at'], reverse=True)

    context = {
        "listings": listings,
    }

    return render(request, "dashboard/impact.html", context)


@login_required
def refer_a_friend(request):
    return render(request, "dashboard/refer_a_friend.html", {})


@login_required
def preferences(request):
    initial = {}

    for (email_list, _) in TransactionalSubscription.EMAIL_LIST_CHOICES:
        transactional_subscription, created = TransactionalSubscription.objects.get_or_create(user=request.user, email_list=email_list)
        initial[email_list] = transactional_subscription.enabled

    # Check Klaviyo subscripton to see if request.user.email is part of the TZezNV segment.
    # try:
    #     klaviyo = KlaviyoAPI(settings.KLAVIYO_API_KEY)
    #     segment_id = "TZezNV"

    #     response = klaviyo.Profiles.get_profiles_in_segment(segment_id, filter=f"equals(email,{request.user.email})")
    #     initial['marketing_outreach'] = len(response.data) > 0
    # except Exception as e:
    #     # Log the error and assume the user is not subscribed
    #     print(f"Error checking Klaviyo subscription: {str(e)}")
    initial['marketing_outreach'] = False

    form = EmailPreferencesForm(initial=initial)

    return render(request, "dashboard/preferences.html", {
        "form": form,
        "email_lists": [],
    })


@login_required
def organization_profile(request):
    if request.user.user_profile.user_role not in [UserRole.NON_PROFIT.value, UserRole.SMALL_BUSINESS.value]:
        return HttpResponseNotFound()

    organization = request.user.organization.first()

    if not organization:
        if request.user.user_profile.user_role == UserRole.NON_PROFIT.value:
            return redirect("onboarding:nonprofit_setup")
        elif request.user.user_profile.user_role == UserRole.SMALL_BUSINESS.value:
            return redirect("onboarding:business_setup")

    if request.method == "POST":
        form = OrganizationSetupForm(request.POST, instance=organization)
        if form.is_valid():
            form.save()
    else:
        form = OrganizationSetupForm(instance=organization)

    context = {"form": form, "organization_id": organization.id}

    return render(request, "dashboard/organization_profile.html", context)


def refer_a_friend(request):
    referral_link = f"{settings.SITE_URL}/referrals/{request.user.id}"

    return render(request, "dashboard/refer_a_friend.html", {
        "referral_link": referral_link,
    })


@login_required
def profile(request):
    user_profile = request.user.user_profile

    if user_profile is None:
        return redirect("user_profile:welcome")

    if request.method == "POST":
        form = UserProfileForm(request.POST, instance=user_profile)

        if form.is_valid():
            messages.success(request, "Your profile has been saved.")
            form.save()
    else:
        form = UserProfileForm(instance=user_profile, user=request.user)

    context = {"form": form}

    return render(request, "dashboard/profile.html", context)


@login_required
def account(request):
    return render(request, "dashboard/account.html")
