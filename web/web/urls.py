"""
URL configuration for web project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import include, path
from event.viewsets import OffPlatformEventViewSet
from favorites.views import FavoriteViewSet
from organization.views import OrganizationViewSet
from project.views import ProjectInquiryViewSet, ProjectViewSet
from rest_framework import routers
from session.views import SessionViewSet
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.shortcuts import redirect
from debug_toolbar.toolbar import debug_toolbar_urls
from django.urls import reverse
from django.conf import settings
from .sitemap import StaticViewSitemap, WordpressPostSitemap, EventSitemap, WebinarSitemap, SuccessStorySitemap, ResourceSitemap
from django.contrib.sitemaps.views import sitemap

admin.site.site_header = "Taproot Plus"
admin.site.site_title = "Taproot Plus"
admin.site.index_title = ""

router = routers.DefaultRouter(trailing_slash=False)
router.register(r"projects", ProjectViewSet)
router.register(r"session", SessionViewSet)
router.register(r"project-inquiries", ProjectInquiryViewSet)
router.register(r"organizations", OrganizationViewSet)
router.register(r"offplatform-events", OffPlatformEventViewSet)
router.register(r"favorites", FavoriteViewSet)

sitemaps = {
    'static': StaticViewSitemap,
    'blogs': WordpressPostSitemap,
    'events': EventSitemap,
    'webinars': WebinarSitemap,
    'success_stories': SuccessStorySitemap,
    'resources': ResourceSitemap,
}

@csrf_exempt
def sendgrid_webhook(request):
    return HttpResponse(status=200)

def redirect_to_signup(request):
    return redirect(reverse("registration:signup_with_role", kwargs={"role": "volunteer"}))

urlpatterns = [
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path("registration/consultants", redirect_to_signup), # TODO
    path("api/sendgrid/events", sendgrid_webhook), # TODO
    path("blog", include("blog.urls")),
    path("events", include("event.urls")),
    path("projects", include("project.urls")),
    path("sessions", include("session.urls")),
    path("dashboard", include("dashboard.urls")),
    path("opportunities", include("opportunity.urls")),
    path("accounts/", include("django.contrib.auth.urls")),
    path("profile", include("user_profile.urls")),
    path("favorites/", include("favorites.urls")),
    path("organization", include("organization.urls")),
    path("onboarding", include("onboarding.urls")),
    path("application", include("application.urls")),
    path("", include("registration.urls")),
    path("", include("mail.urls")),
    path("", include("marketing.urls")),
    # path("api/", include(router.urls)),
    # path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
    path("admin/", admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('accounts/', include('allauth.socialaccount.urls')),
    path('hijack/', include('hijack.urls')),
]

if settings.DEBUG:
    urlpatterns = urlpatterns+ debug_toolbar_urls()