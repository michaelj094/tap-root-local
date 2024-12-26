from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from blog.wordpress_service import fetch_posts, fetch_total_count, fetch_resources, fetch_case_studies
from math import ceil
from event.views import get_sitemap_urls
from django.core.cache import cache
from django.conf import settings


class StaticViewSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.9

    def items(self):
        return [
            'marketing:index',
            'marketing:about',
            'marketing:nonprofits',
            'marketing:terms',
            'marketing:partner',
            'marketing:privacy',
            'marketing:support_taproot',
            'marketing:smallbusinesses',
            'marketing:build_program',
            'marketing:finance',
            'marketing:taproot_plus',
            'marketing:companies',
            'marketing:newsletter',
            'marketing:grantmakers',
            'marketing:volunteers',
            'marketing:faq',
            'marketing:careers',
            'marketing:research',
            'marketing:webinars',
            'marketing:board',
            'marketing:search',
            'marketing:financials',
            'marketing:press',
            'marketing:success_stories',
            'marketing:contact',
            'marketing:newsletter_signup',
            'marketing:team',
            'marketing:partners',
            'marketing:get_started',
            'marketing:get_started_volunteer',
            'marketing:get_started_company',
            'marketing:get_started_grantmaker',
            'marketing:get_started_small_business',
            'marketing:business_plan',
            'marketing:design_creative',
            'marketing:leadership',
            'marketing:information_technology',
            'marketing:marketing_communication',
            'marketing:operation_analytics',
            'marketing:software_engineering',
            'marketing:writing',
            'marketing:deia',
            'marketing:resources',
            'event:index',
        ]

    def location(self, item):
        return reverse(item)


class WordpressPostSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.8

    def items(self):
        # Try to get posts from cache first
        cache_key = 'wordpress_sitemap_posts'
        cached_posts = cache.get(cache_key)
        
        if cached_posts is not None and not settings.DEBUG:
            return cached_posts

        # If not in cache, fetch posts
        total_count = fetch_total_count(endpoint="posts")
        per_page = 100  # WordPress max per page
        total_pages = ceil(total_count / per_page)
        
        all_posts = []
        for page in range(1, total_pages + 1):
            posts = fetch_posts(page=page, per_page=per_page)
            all_posts.extend(posts)
        
        # Cache for 12 hours (43200 seconds)
        cache.set(cache_key, all_posts, 43200)
            
        return all_posts

    def location(self, item):
        return reverse("blog:show", kwargs={"slug": item["slug"]})

    def lastmod(self, item):
        # WordPress provides modified date in the response
        if "modified" in item:
            return item["modified"]
        return None


class EventSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.5

    def items(self):
        return get_sitemap_urls()

    def location(self, obj):
        return reverse('event:show', kwargs={'slug': obj})


class SuccessStorySitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.5

    def items(self):
        # Try to get case studies from cache first
        cache_key = 'success_story_sitemap_slugs'
        cached_slugs = cache.get(cache_key)
        
        if cached_slugs is not None and not settings.DEBUG:
            return cached_slugs

        # If not in cache, fetch case studies
        case_studies = fetch_case_studies(case_study_category=None, casestudy_tag=None, page=1, per_page=100)
        slugs = [case_study['slug'] for case_study in case_studies]
        
        # Cache for 12 hours (43200 seconds)
        cache.set(cache_key, slugs, 43200)
            
        return slugs

    def location(self, obj):
        return reverse('marketing:show_success_story', kwargs={'slug': obj})


class ResourceSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.5
    per_page = 100

    def items(self):
        cache_key = 'resource_sitemap_items'
        cached_resources = cache.get(cache_key)
        
        if cached_resources is not None and not settings.DEBUG:
            return cached_resources

        count = fetch_total_count(endpoint="resources", extra_params={"resources_tag_exclude": 95})
        pages = ceil(count / self.per_page)
        
        all_resources = []
        for page in range(1, pages + 1):
            resources = fetch_resources({"per_page": self.per_page, "status": "publish", "page": page, "resources_tag_exclude": 95})
            all_resources.extend(resources)
        
        # Cache for 12 hours (43200 seconds)
        cache.set(cache_key, all_resources, 43200)
            
        return all_resources
    
    def location(self, obj):
        return reverse('marketing:show_resource', kwargs={'slug': obj['slug']})


class WebinarSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.5

    def items(self):
        return fetch_resources({"page": 1, "per_page": 100, "resources_tag": "95", "status": "publish"})

    def location(self, obj):
        return reverse('marketing:show_webinar', kwargs={'slug': obj['slug']})

