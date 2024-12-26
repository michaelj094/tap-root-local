from datetime import datetime, time, timedelta
from django.utils.dateparse import parse_datetime

from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from datetime import timezone as dt_timezone
from project.models import Project, ProjectInquiry, ProjectInquiryState
from session.models import Session, SessionInquiry, SessionInquiryState
from django.contrib import messages
from .forms import ApplicationForm
from django.http import JsonResponse
from utils.mixpanel import track_volunteer_application
import json
import pytz


@login_required
def apply_or_edit(request, type, id):
    draft_inquiry = None

    if type == 'project':
        project = get_object_or_404(Project, id=id)
        opportunity = project.to_search_result()

        draft_inquiry, created = ProjectInquiry.objects.get_or_create(
            user=request.user,
            project=project,
            defaults={
                'state': ProjectInquiryState.DRAFT.value,
                'time_slots': [],
                'created_at': timezone.now(),
                'updated_at': timezone.now(),
                'decision_deadline': timezone.now() + timezone.timedelta(days=7)
            }
        )
    elif type == 'session':
        session = get_object_or_404(Session, id=id)
        opportunity = session.to_search_result()

        draft_inquiry, created = SessionInquiry.objects.get_or_create(
            user=request.user,
            session=session,
            defaults={
                'state': SessionInquiryState.DRAFT.value,
                'time_slots': [],
                'created_at': timezone.now(),
                'updated_at': timezone.now(),
                'decision_deadline': timezone.now() + timezone.timedelta(days=7)
            }
        )
    else:
        raise Http404("Invalid opportunity type")

    if request.method == "POST":
        form = ApplicationForm(request.POST)

        # Save timezone from the hidden input if provided
        user_timezone = request.POST.get('user_timezone')
        if user_timezone:
            user_profile = request.user.user_profile
            user_profile.timezone_identifier = user_timezone
            # We don't need to set timezone_offset as it can be derived from identifier
            user_profile.save()

        # Parse JSON data for React requests
        if request.headers.get('React') == 'true':
            data = json.loads(request.body)
            slot_str = data.get("slot")
            week_offset = int(data.get('week_offset', 0))  # Get week_offset from JSON data
        else:
            slot_str = request.POST.get("slot")

        if slot_str:
            try:
                # Parse the datetime and make it timezone-aware
                slot = parse_datetime(slot_str)
                if slot is None:
                    raise ValueError("Invalid datetime format")
                
                # Convert to UTC for storage
                if slot.tzinfo is None:
                    user_timezone = request.user.user_profile.timezone_identifier if (request.user.user_profile and request.user.user_profile.timezone_identifier) else 'UTC'
                    user_tz = pytz.timezone(user_timezone)
                    slot = user_tz.localize(slot)
                
                # Convert to UTC for storage
                slot = slot.astimezone(pytz.UTC)
                
                # Update the time_slots list
                current_slots = list(draft_inquiry.time_slots)  # Convert to list to make it mutable
                if slot in current_slots:
                    current_slots.remove(slot)
                else:
                    current_slots.append(slot)
                
                draft_inquiry.time_slots = current_slots
                draft_inquiry.save()
                
            except ValueError as e:
                print(f"Error parsing datetime: {slot_str}, error: {e}")
                return JsonResponse({"error": "Invalid datetime format"}, status=400)

        else:
            if len(draft_inquiry.time_slots) < 5:
                form.add_error(None, "Please select at least five time slots.")
                
            if form.is_valid():
                if type == 'project':
                    draft_inquiry.qualifications = form.cleaned_data.get('experience_description')
                    draft_inquiry.state = ProjectInquiryState.APPLIED.value
                elif type == 'session':
                    draft_inquiry.interest = form.cleaned_data.get('experience_description')
                    draft_inquiry.state = SessionInquiryState.APPLIED.value

                draft_inquiry.save()

                try:
                    track_volunteer_application(request.user, opportunity.id, {})
                except Exception as e:
                    print(e)

                return redirect(reverse('application:success'))
    else:
        form = ApplicationForm(initial={
            'experience_description': draft_inquiry.qualifications if type == 'project' else draft_inquiry.interest
        })

    date_str = request.GET.get('date')
    if date_str:
        try:
            selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            selected_date = timezone.now().date()
    else:
        selected_date = timezone.now().date()

    today = timezone.now().date()

    if request.method == "POST":
        data = json.loads(request.body)
        week_offset = int(data.get('week_offset', 0))
    else:
        week_offset = int(request.GET.get('week_offset', 0))

    week_start = selected_date - timedelta(days=today.weekday()) + timedelta(weeks=week_offset)
    week_end = week_start + timedelta(days=6)
    week_days = [week_start + timedelta(days=i) for i in range(7)]
    prev_week = week_start - timedelta(days=7)
    next_week = week_start + timedelta(days=7)

    time_slots = []
    for hour in range(8, 20):  # Assuming 8 AM to 8 PM
        for minute in (0, 30):
            slot_time = time(hour, minute)
            time_slots.append(slot_time)

    calendar_slots = []  # Prepare the time slots with datetime objects
    selected_slots = set(draft_inquiry.time_slots)

    for day in week_days:
        for hour in range(8, 20):  # Assuming 8 AM to 8 PM
            for minute in (0, 30):
                slot_time = time(hour, minute)
                slot_datetime = datetime.combine(day, slot_time)  # Keep it naive for local time interpretation

                user_timezone = request.user.user_profile.timezone_identifier if (request.user.user_profile and request.user.user_profile.timezone_identifier) else 'UTC'
                user_tz = pytz.timezone(user_timezone)
                now = timezone.now().astimezone(user_tz)
                
                slot_datetime_utc = user_tz.localize(slot_datetime).astimezone(pytz.UTC)
                
                calendar_slots.append({
                    "day": day,
                    "time_slot": slot_time,
                    "slot_datetime": slot_datetime,
                    "is_disabled": slot_datetime_utc < now.replace(tzinfo=dt_timezone.utc),  # Compare naive datetimes
                    "is_selected": slot_datetime_utc in selected_slots,
                })

    calendar = {
        'today': today,
        'week_offset': week_offset,
        'week_start': week_start,
        'week_end': week_end,
        'prev_week': prev_week,
        'next_week': next_week,
        'time_slots': time_slots,
        'calendar_slots': calendar_slots,
        'selected_slots': draft_inquiry.time_slots,
        'week_days': week_days
    }

    context = {
        "form": form,
        "calendar": calendar,
        "opportunity": opportunity,
        "type": type,
        "id": id
    }

    if request.headers.get('HX-Request') == 'true':
        return render(request, "application/partials/calendar.html", context)
    elif request.headers.get('React') == 'true':
        return JsonResponse(calendar)
    else:
        return render(request, "application/apply.html", context)


@login_required
def success(request):
    return render(request, "application/success.html")


@login_required
def withdraw(request, type, id):
    if type == 'project':
        inquiry = get_object_or_404(ProjectInquiry, id=id)
    elif type == 'session':
        inquiry = get_object_or_404(SessionInquiry, id=id)
    else:
        return Http404()

    if inquiry.user != request.user:
        return HttpResponseForbidden("You do not have permission to withdraw this inquiry.")
    
    if type == 'project':
        inquiry.state = ProjectInquiryState.CANCELLED.value
    elif type == 'session':
        inquiry.state = SessionInquiryState.CANCELLED.value

    inquiry.save()

    messages.success(request, "Your application has been withdrawn.")
        
    response = HttpResponse()
    response['HX-Refresh'] = 'true'
    return response


@login_required
def start(request, type, id):
    return redirect(reverse('dashboard:applications'))
