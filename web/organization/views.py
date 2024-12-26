from django.shortcuts import render
from rest_framework import viewsets
from .models import Organization
from .serializers import OrganizationSerializer
from .forms import OrganizationRegistrationForm, OrganizationSetupForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from user_profile.models import UserRole
from django.http import HttpResponseNotFound
from blog.wordpress_service import fetch_events
from user_profile.models import ProfileCategory, ProfileCategoryType

"""
The signup flow for a nonprofit is as follows:
- organization:welcome
- organization:setup
- user_profile:profile
- organization:success
"""


class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer
