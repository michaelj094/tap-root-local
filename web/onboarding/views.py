from django.shortcuts import render
from organization.models import Organization
from .forms import SmallBusinessSetupForm
from django.contrib.auth.decorators import login_required
from user_profile.models import ProfileCategory, ProfileCategoryType, UserStrength, UserCause, UserProfile
from user_profile.forms import UserProfileForm
from dashboard.forms import EmailPreferencesForm
from django.shortcuts import redirect
from blog.wordpress_service import fetch_events
from user_profile.models import UserRole
from django.http import HttpResponseNotFound
from organization.forms import OrganizationRegistrationForm, OrganizationSetupForm
from django.urls import reverse
from mail.models import TransactionalSubscription
from mail.views import has_klaviyo_attribute
from utils.mixpanel import track_nonprofit_signup, identify_user


@login_required
def volunteer_welcome(request):
    return render(request, "onboarding/volunteer/welcome.html", {})


@login_required
def volunteer_strengths(request):
    categories = ProfileCategory.objects.filter(type=ProfileCategoryType.PROFESSIONAL_STRENGTH.value)
    subcategories = ProfileCategory.objects.filter(parent__in=categories)

    user_strengths = UserStrength.objects.filter(user=request.user)

    context = {
        "categories": categories,
        "subcategories": subcategories,
        "user_strengths": user_strengths,
        "type": "strength",
    }

    return render(request, "onboarding/volunteer/strengths.html", context)


@login_required
def volunteer_causes(request):
    categories = ProfileCategory.objects.filter(type=ProfileCategoryType.CAUSE.value)
    selections = UserCause.objects.filter(user=request.user)

    context = {
        "categories": categories,
        "selections": selections,
        "type": "cause",
    }

    return render(request, "onboarding/volunteer/causes.html", context)


@login_required
def volunteer_get_involved(request):
    return render(request, "onboarding/volunteer/get_involved.html", {})


@login_required
def volunteer_resources(request):
    processed_events = fetch_events()

    context = {
        "events": processed_events
    }

    return render(request, "onboarding/volunteer/resources.html", context)


@login_required
def volunteer_success(request):
    return render(request, "onboarding/volunteer/success.html", {})


@login_required
def nonprofit_register(request):
    if request.user.user_profile.user_role not in [UserRole.NON_PROFIT.value, UserRole.SMALL_BUSINESS.value]:
        return HttpResponseNotFound()
    
    try:
        organization = request.user.organization.first()
        if not organization:
            organization = Organization.objects.create(user=request.user)
    except Organization.MultipleObjectsReturned:
        # Handle the case where multiple organizations exist
        organization = request.user.organization.first()

    if request.method == "POST":
        form = OrganizationRegistrationForm(request.POST, instance=organization)
        if form.is_valid():
            form.save()

            try:
                track_nonprofit_signup(request.user, {})
            except Exception as e:
                print(e)
            
            return redirect("onboarding:nonprofit_setup")
    else:
        form = OrganizationRegistrationForm(instance=organization)
    
    return render(request, "onboarding/nonprofit/register.html", {"form": form})


@login_required
def nonprofit_welcome(request):
    return render(request, "onboarding/nonprofit/welcome.html", {})


@login_required
def nonprofit_resources(request):
    categories = ProfileCategory.objects.filter(type=ProfileCategoryType.CAUSE.value, parent__isnull=True)

    processed_events = fetch_events()

    context = {
        "events": processed_events,
        "categories": categories
    }

    return render(request, "onboarding/nonprofit/resources.html", context)


@login_required
def nonprofit_programs(request):
    return render(request, "onboarding/nonprofit/programs.html", {})


@login_required
def nonprofit_success(request):
    return render(request, "onboarding/nonprofit/success.html", {})


@login_required
def nonprofit_setup(request):
    if request.user.user_profile.user_role not in [UserRole.NON_PROFIT.value, UserRole.SMALL_BUSINESS.value]:
        return HttpResponseNotFound()
    
    try:
        organization = request.user.organization.first()
        if not organization:
            organization = Organization.objects.create(user=request.user)
    except Organization.MultipleObjectsReturned:
        organization = request.user.organization.first()

    if request.method == "POST":
        form = OrganizationSetupForm(request.POST, instance=organization)
        if form.is_valid():
            form.save()
            try:
                identify_user(request.user, {
                    'organization_location_country': organization.location_country,
                    'user_role': UserRole(request.user.user_profile.user_role).name if request.user.user_profile.user_role else None,
                })
            except Exception as e:
                print(f"Error identifying user in Mixpanel: {e}")
            return redirect(reverse("onboarding:nonprofit_welcome"))
    else:
        form = OrganizationSetupForm(instance=organization)
    
    return render(request, "onboarding/nonprofit/setup.html", {"form": form})


@login_required
def preferences(request):
    initial = {}

    for (email_list, _) in TransactionalSubscription.EMAIL_LIST_CHOICES:
        transactional_subscription, created = TransactionalSubscription.objects.get_or_create(user=request.user, email_list=email_list)
        initial[email_list] = transactional_subscription.enabled

    initial["marketing_outreach"] = has_klaviyo_attribute(request.user.email, "newsletter_general")

    form = EmailPreferencesForm(initial=initial)

    if request.user.user_profile.user_role == UserRole.SMALL_BUSINESS.value:
        if 'project_check_ins' in form.fields:
            del form.fields['project_check_ins']

    context = {
        "form": form,
    }

    return render(request, "onboarding/preferences.html", context)


@login_required
def profile(request):
    user_profile, created = UserProfile.objects.get_or_create(user=request.user, defaults={
        "country": "US",
    })

    if request.method == "POST":
        form = UserProfileForm(request.POST, instance=user_profile)

        if form.is_valid():
            form.save()

            return redirect(reverse("onboarding:preferences"))
    else:
        form = UserProfileForm(instance=user_profile, user=request.user)

    context = {
        "form": form,
    }

    return render(request, "onboarding/profile.html", context)

def business_edit_organization(request):
    organization, created = Organization.objects.get_or_create(user=request.user, defaults={'is_business': True})

    if request.method == "POST":
        form = SmallBusinessSetupForm(request.POST, instance=organization)
        if form.is_valid():
            organization = form.save(commit=False)
            organization.is_business = True
            organization.identification_authority = 'US_EIN'
            organization.save()
            # Add success message or redirect here if needed

            return redirect(reverse("onboarding:business_welcome"))
    else:
        form = SmallBusinessSetupForm(instance=organization)

    context = {
        "organization": organization,
        "form": form,
    }

    return render(request, "onboarding/business/profile.html", context)


def business_welcome(request):
    return render(request, "onboarding/business/welcome.html", {})


def business_resources(request):
    processed_events = fetch_events()

    context = {
        "events": processed_events
    }

    return render(request, "onboarding/business/resources.html", context)


def business_programs(request):
    return render(request, "onboarding/business/programs.html", {})


def business_success(request):
    return render(request, "onboarding/business/success.html", {})