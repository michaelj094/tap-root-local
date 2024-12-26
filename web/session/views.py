from datetime import datetime

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden, HttpResponseNotFound
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from rest_framework import viewsets
from django.contrib import messages
from .forms import SessionForm
from .models import Session, SessionInquiry, SessionInquiryState, SessionState
from user_profile.models import UserRole
from .serializers import SessionSerializer
from utils.mixpanel import track_session_request


class SessionViewSet(viewsets.ModelViewSet):
    queryset = Session.objects.all()
    serializer_class = SessionSerializer

@login_required
def create_or_edit_session(request, id=None):
    if not request.user.is_authenticated:
        return HttpResponseForbidden()
    
    session = get_object_or_404(Session, id=id) if id else None

    if not request.user.user_profile:
        messages.error(request, "Please complete your profile before creating a project.")
        return redirect(reverse("onboarding:profile"))

    if request.user.user_profile.user_role == UserRole.VOLUNTEER.value:
        return HttpResponseNotFound()

    if not request.user.organization.first():
        messages.error(request, "Please complete your organization profile before creating a session.")
        return redirect(reverse("onboarding:business_edit_organization"))
    
    if session and session.organization.user != request.user:
        return HttpResponseNotFound()

    if request.method == "POST":
        form = SessionForm(request.POST, instance=session)
        if form.is_valid():
            session = form.save(commit=False)
            session.user = request.user
            session.organization = request.user.organization.first()
            session.advice_type = form.cleaned_data['advice_type']
            
            if 'action' in request.POST and request.POST['action'] == 'submit':
                session.state = SessionState.PENDING.value
            else:
                session.state = SessionState.DRAFT.value
            
            session.save()
            form.save_m2m()

            if 'action' in request.POST and request.POST['action'] == 'submit':
                try:
                    track_session_request(request.user, session.id, {
                        'state': session.state,
                        'support_type': session.advice_type,
                    })
                except Exception as e:
                    print(e)

                return redirect('dashboard:session_submitted', id=session.id)
            else:
                return redirect('dashboard:sessions')
        else:
            print(form.errors)
    else:
        form = SessionForm(instance=session)

    return render(request, 'session/create_session.html', {'form': form})


@login_required
def submitted(request, id):
    session = get_object_or_404(Session, id=id)
    messages.success(request, "Thank you. Your session has been submitted and will be reviewed by our team.")
    return render(request, 'session/submitted.html', {'session': session, 'type': 'session'})


def show(request, id):
    session = get_object_or_404(Session, pk=id)

    opportunity = session.to_search_result()

    sessions = Session.objects.filter(state="published",archived=False)[0:3]
    results = [session.to_search_result() for session in sessions]
    
    show_apply_button = False

    if request.user.is_authenticated:
        applied = SessionInquiry.objects.filter(user=request.user, session=session).exists()
        
        if request.user.user_profile.user_role == UserRole.VOLUNTEER.value:
            show_apply_button = True
    else:
        show_apply_button = True
        applied = False

    context = {
        "opportunity": opportunity,
        "results": results,
        "applied": applied,
        "show_apply_button": show_apply_button
    }

    return render(request, "opportunity/show.html", context)


@login_required
def session_inquiry_start(request, id):
    session_inquiry = get_object_or_404(SessionInquiry, id=id)

    if session_inquiry.user != request.user:
        return HttpResponseForbidden("You do not have permission.")

    session_inquiry.state = SessionInquiryState.STARTED.value
    session_inquiry.save()

    response = HttpResponse()
    response['HX-Refresh'] = 'true'
    return response
