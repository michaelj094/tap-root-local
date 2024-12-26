from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt
from user_profile.models import UserRole
from .forms import UserProfileForm
from .models import UserProfile, ProfileCategory, ProfileCategoryType, UserStrength, UserCause
from project.models import Organization
from dashboard.forms import EmailPreferencesForm
from utils.mixpanel import identify_user
import json


def get_involved(request):
    return render(request, "user_profile/setup/get_involved.html", {})


@login_required
def select_cause(request):
    category_id = request.GET.get("category")
    category = ProfileCategory.objects.get(id=category_id)

    UserCause.objects.create(user=request.user, category=category)

    user_causes = UserCause.objects.filter(user=request.user)

    context = {
        "selections": user_causes,
        "type": "cause",
    }

    return render(request, "user_profile/partials/selections.html", context)


@login_required
@csrf_exempt
def uploadcare(request):
    if request.method == "POST":
        data = json.loads(request.body)
        cdn = data.get("cdn", None)
        organization_id = data.get("organization_id", None)

        if organization_id == "null":
            organization_id = None

        if organization_id:
            try:
                organization = Organization.objects.get(id=organization_id)
                organization.bytescale_id = cdn
                organization.save()
            except Organization.DoesNotExist:
                pass
        else:
            request.user.user_profile.bytedance_profile_image_url = cdn
            request.user.user_profile.save()

        return JsonResponse({"cdnUrl": request.user.user_profile.bytedance_profile_image_url})
    else:
        organization_id = request.GET.get("organization_id")

        if organization_id == "null":
            organization_id = None

        if organization_id:
            try:
                organization = Organization.objects.get(id=organization_id)
                return JsonResponse({"cdnUrl": organization.bytescale_id})
            except Organization.DoesNotExist:
                return JsonResponse({"cdnUrl": None})
        else:
            return JsonResponse({"cdnUrl": request.user.user_profile.bytedance_profile_image_url})


@login_required
def remove_selection(request):
    id = request.GET.get("id")
    type = request.GET.get("type")
    selections = []

    if type == "strength":
        UserStrength.objects.filter(user=request.user, id=id).delete()
        selections = UserStrength.objects.filter(user=request.user)
    elif type == "cause":
        UserCause.objects.filter(user=request.user, id=id).delete()
        selections = UserCause.objects.filter(user=request.user)

    context = {
        "selections": selections,
        "type": type,
    }

    return render(request, "user_profile/partials/selections.html", context)


@login_required
def strengths_category(request):
    type = request.GET.get("type")
    category_id = request.GET.get("category")
    category = ProfileCategory.objects.get(id=category_id)
    subcategories = ProfileCategory.objects.filter(parent=category)

    context = {
        "subcategories": subcategories,
        "type": type,
    }

    return render(request, "user_profile/partials/subcategories.html", context)


@login_required
def select_subcategory(request):
    type = request.GET.get("type")
    subcategory_id = request.GET.get("subcategory")
    subcategory = ProfileCategory.objects.get(id=subcategory_id)

    UserStrength.objects.create(user=request.user, category=subcategory)

    selections = UserStrength.objects.filter(user=request.user)

    context = {
        "selections": selections,
        "type": type,
    }

    return render(request, "user_profile/partials/selections.html", context)


# TODO maybe old?
@login_required
def create_profile(request):
    try:
        profile = request.user.user_profile
    except UserProfile.DoesNotExist:
        profile = None

    if request.method == "POST":
        form = UserProfileForm(request.POST, instance=UserProfile)

        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user

            profile.save()

            try:
                identify_user(request.user, {
                    'location_country': profile.location_country,
                    'user_role': UserRole(profile.user_role).name if profile.user_role else None,
                })
            except Exception as e:
                print(f"Error identifying user in Mixpanel: {e}")

            return redirect("dashboard:profile")
    else:
        form = UserProfileForm(instance=profile, user=request.user)

    context = {"form": form}

    return render(request, "user_profile/create.html", context)
