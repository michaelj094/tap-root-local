from django.http import HttpResponsePermanentRedirect
from django.core.cache import cache
from django.conf import settings
from seo.models import Redirect
from organization.models import PartnerOrganization
from utils.mixpanel import track_page_view
from .redirects import REDIRECTS

import logging

logger = logging.getLogger(__name__)


class RedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Only process redirects for taprootfoundation.org domain
        if not settings.DEBUG and 'taprootfoundation.org' not in request.get_host():
            return self.get_response(request)
            
        # Strip leading slash to match REDIRECTS keys
        path = request.path.lstrip('/')
        if path in REDIRECTS:
            return HttpResponsePermanentRedirect(REDIRECTS[path])
        return self.get_response(request)


class AnalyticsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        
        # Only track page views for HTML responses
        if (response.get('Content-Type', '').startswith('text/html') and 
            not request.path.startswith('/static/') and 
            not request.path.startswith('/media/')) and request.method == 'GET':
            
            try:
                if request.user.is_authenticated:
                    track_page_view(
                        user=request.user,
                        page_name=request.path,
                        properties={
                            'method': request.method,
                            'status_code': response.status_code,
                            'referrer': request.META.get('HTTP_REFERER'),
                            'user_agent': request.META.get('HTTP_USER_AGENT'),
                        }
                    )
            except Exception as e:
                # Log error but don't interrupt response
                print(f"Error tracking page view: {str(e)}")

        return response


class PartnerSubdomainMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.partner = None
        host = request.get_host().lower()
        
        # Skip for main domain
        if host == settings.SITE_URL.lower():
            return self.get_response(request)
            
        # Extract subdomain
        domain_parts = host.split('.')
        if len(domain_parts) > 2:
            subdomain = domain_parts[0]
            try:
                request.partner = PartnerOrganization.objects.get(slug=subdomain)
                # Only set custom CSRF domain if we have a valid partner
                # if request.partner:
                #     base_domain = '.'.join(domain_parts[-2:])
                #     settings.CSRF_COOKIE_DOMAIN = f'.{base_domain}'
                #     # Also set session cookie domain to match CSRF domain
                #     settings.SESSION_COOKIE_DOMAIN = f'.{base_domain}'
            except PartnerOrganization.DoesNotExist:
                pass

        response = self.get_response(request)
        
        # Only modify cookies if we have a valid partner
        # if request.partner and ('csrftoken' in response.cookies or 'sessionid' in response.cookies):
        #     cookie_domain = settings.CSRF_COOKIE_DOMAIN
        #     if 'csrftoken' in response.cookies:
        #         response.cookies['csrftoken']['domain'] = cookie_domain
        #     if 'sessionid' in response.cookies:
        #         response.cookies['sessionid']['domain'] = cookie_domain
            
        return response


class DomainRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.primary_domain = "taprootfoundation.org"

    def __call__(self, request):
        if settings.DEBUG:
            return self.get_response(request)

        # Only process if we're on the secondary domain
        if request.get_host() == "taprootplus.org":
            # Get full URL path including query parameters and remove leading slash
            full_path = request.get_full_path().lstrip('/')

            try:
                redirect = Redirect.objects.get(
                    old_url=full_path
                )
                new_url = redirect.new_url
                # Construct the URL properly - don't add slash if new_url is empty
                return HttpResponsePermanentRedirect(
                    f"https://{self.primary_domain}" + (f"/{new_url}" if new_url else "")
                )
            except Redirect.DoesNotExist:
                new_url = None

        return self.get_response(request)
