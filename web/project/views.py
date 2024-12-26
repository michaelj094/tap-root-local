from django.shortcuts import get_object_or_404, render, redirect
from rest_framework import viewsets
from django.urls import reverse
from django.http import HttpResponseForbidden
from .forms import ProjectForm, ProjectConfirmationForm
from .models import Project, ProjectInquiry, ProjectState
from .serializers import ProjectInquirySerializer, ProjectSerializer
from user_profile.models import UserRole
from project.models import ProjectTemplate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from utils.mixpanel import track_project_request
from django.db.models import Q


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class ProjectInquiryViewSet(viewsets.ModelViewSet):
    queryset = ProjectInquiry.objects.all()
    serializer_class = ProjectInquirySerializer


@login_required
def create_or_edit_project(request, id=None):
    if not request.user.is_authenticated or request.user.user_profile.user_role not in [UserRole.NON_PROFIT.value]:
        return HttpResponseForbidden()
    
    if not request.user.user_profile:
        messages.error(request, "Please complete your profile before creating a project.")
        return redirect(reverse("onboarding:profile"))
    
    if not request.user.organization:
        messages.error(request, "Please complete your organization profile before creating a session.")
        return redirect(reverse("onboarding:business_edit_organization"))

    project = get_object_or_404(Project, id=id) if id else None

    project_templates = ProjectTemplate.objects.filter(is_archived=False)

    project_template_id = request.GET.get("template", None)

    initial_data = {}

    if project_template_id:
        project_template_id = int(project_template_id)
        initial_data["template"] = project_template_id
        initial_data["needs_accomplish"] = project_templates.get(id=project_template_id).needs_accomplish
        initial_data["needs_value"] = project_templates.get(id=project_template_id).needs_value

    if id and project.user != request.user:
        return HttpResponseForbidden()

    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            project = form.save(commit=False)
            project.user = request.user
            project.organization = request.user.organization.first()

            if request.POST.get("action") == "save_draft":
                messages.success(request, "Draft saved successfully.")

                project.state = ProjectState.DRAFT.value
                project.save()

                return redirect(reverse("dashboard:edit_project", args=[project.id]))
            else:
                if project.state == ProjectState.PUBLISHED.value:
                    project.state = ProjectState.NPO_REVIEW_EDIT.value
                    project.save()
                    messages.success(request, "Your project has been updated and will be reviewed by our team.")
                    return redirect(reverse("dashboard:index"))
                else:
                    project.state = ProjectState.DRAFT.value
                    project.save()
                    return redirect(reverse("dashboard:confirm_project", args=[project.id]))
    else:
        form = ProjectForm(instance=project, initial=initial_data)

    context = {
        "form": form,
        "project_template_id": project_template_id,
        "project_templates": project_templates,
        "show_templates": True
    }

    return render(request, 'project/create_project.html', context)


@login_required
def submitted(request, id):
    return render(request, 'project/submitted.html', {'type': 'project'})


@login_required
def confirm_project(request, id):
    project = get_object_or_404(Project, id=id)

    if request.method == "POST":
        form = ProjectConfirmationForm(request.POST)

        if form.is_valid():
            project.state = ProjectState.APPLIED.value
            project.save()

            try:
                track_project_request(request.user, project.id, {})
            except Exception as e:
                print(e)

            return redirect(reverse("dashboard:submitted", args=[project.id]))
    else:
        form = ProjectConfirmationForm()

    context = {
        "project": project,
        "form": form,
    }

    messages.success(request, "Thank you. Your project has been submitted and will be reviewed by our team.")

    # TODO: Send email to admins

    return render(request, 'project/confirm_project.html', context)


def show(request, id):
    item = get_object_or_404(Project, pk=id)

    opportunity = item.to_search_result()

    projects = Project.objects.exclude(
        Q(pk=item.pk) | 
        Q(state__in=[
            ProjectState.DRAFT.value,
            ProjectState.APPLIED.value,
            ProjectState.REJECTED.value,
            ProjectState.ADMIN_CLOSE.value
        ])
    )[:3]
    results = [project.to_search_result() for project in projects]
    
    show_apply_button = False

    if request.user.is_authenticated:
        applied = ProjectInquiry.objects.filter(user=request.user, project=item).exists()
        
        if request.user.user_profile.user_role == UserRole.VOLUNTEER.value:
            show_apply_button = True
    else:
        show_apply_button = True
        applied = False

    context = {
        "opportunity": opportunity,
        "results": results,
        "applied": applied,
        "show_apply_button": show_apply_button,
    }

    return render(request, "opportunity/show.html", context)
