from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps
from django.urls import reverse
from django.views.decorators.cache import cache_page
from django.conf import settings


def email_verified_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.is_authenticated:
            if not request.user.email_verified:
                messages.warning(
                    request, "Please verify your email address to access this page."
                )
                return redirect(reverse("registration:verify"))
        return view_func(request, *args, **kwargs)

    return _wrapped_view


def cache_page_in_production(timeout):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if settings.DEBUG:
                return view_func(request, *args, **kwargs)
            else:
                return cache_page(timeout)(view_func)(request, *args, **kwargs)

        return _wrapped_view

    return decorator
