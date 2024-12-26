from django.shortcuts import render
from blog.wordpress_service import fetch_events
from django.http import HttpResponseNotFound, HttpResponsePermanentRedirect

def index(request):
    events = fetch_events(first=10)

    events = sorted(events, key=lambda x: x['custom_date'], reverse=False)

    context = {
        "events": events
    }
    
    return render(request, "event/index.html", context)


def show(request, slug):
    events = fetch_events(slug=slug)

    if len(events) == 0:
        return HttpResponseNotFound("Event not found")

    event = events[0]

    if not event or event['slug'] != slug:
        return HttpResponseNotFound("Event not found")
    
    if not request.path.endswith('/'):
        return HttpResponsePermanentRedirect(request.path + '/')

    context = {
        "event": event
    }

    return render(request, "event/show.html", context)


def get_sitemap_urls():
    events = fetch_events(first=100)  # Fetch all events without limit
    return [event['slug'] for event in events]
