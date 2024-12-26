from django import template
from marketing.models import Resource
from project.models import Project, ProjectState
from blog.wordpress_service import fetch_events, fetch_case_studies
from django.conf import settings
from django.core.cache import cache
from django.urls import reverse
from datetime import datetime
register = template.Library()


@register.filter(name='format_date')
def format_date(value):
    if not value:
        return ''
    if isinstance(value, str):
        try:
            value = datetime.fromisoformat(value.replace('Z', '+00:00'))
        except ValueError:
            return value
    return value.strftime('%B %d, %Y')


@register.simple_tag
def absolute_url(view_name, *args, **kwargs):
    url = reverse(view_name, args=args, kwargs=kwargs)
    return f'{settings.SITE_URL}{url}'


@register.simple_tag
def get_case_studies():
    cache_key = 'case_studies'
    case_studies = cache.get(cache_key)

    if not case_studies:
        case_studies = fetch_case_studies(per_page=3)

        if not settings.DEBUG:
            cache.set(cache_key, case_studies, timeout=60 * 5)

    return case_studies


@register.simple_tag
def get_latest_events():
    cache_key = 'latest_events'
    events = cache.get(cache_key)

    if not events:
        events = fetch_events(first=4)

        if not settings.DEBUG:
            cache.set(cache_key, events, timeout=60 * 5)

    return events


@register.simple_tag
def get_latest_opportunities(limit=3):
    cache_key = f'latest_opportunities_{limit}'
    latest_opportunities = cache.get(cache_key)

    if not latest_opportunities:
        projects = Project.objects.select_related('organization').filter(state=ProjectState.PUBLISHED.value).order_by('-created_at')[:limit]
        latest_opportunities = [project.to_search_result() for project in projects]

        if not settings.DEBUG:
            cache.set(cache_key, latest_opportunities, timeout=60 * 5)

    return latest_opportunities


@register.simple_tag
def get_latest_events(limit=2):
    cache_key = f'latest_events_{limit}'
    events = cache.get(cache_key)

    if not events:
        events = fetch_events(first=limit)

        if not settings.DEBUG:
            cache.set(cache_key, events, timeout=60 * 5)

    return events


@register.simple_tag
def get_resources():
    return Resource.objects.all()
