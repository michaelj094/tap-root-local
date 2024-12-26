from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .forms import ContactForm, GatedContentForm, NewsletterForm
from blog.wordpress_service import fetch_events, fetch_total_count
from blog.wordpress_service import fetch_case_studies, fetch_casestudy_tags, fetch_case_study, fetch_webinar, fetch_faqs
from dashboard.decorators import cache_page_in_production
from django.conf import settings
from django.core.cache import cache
from django.core.paginator import Paginator
from django.http import HttpResponseNotFound, HttpResponsePermanentRedirect
from blog.wordpress_service import fetch, fetch_resource, fetch_posts, fetch_resources
from utils.mail import send_email
from django.http import JsonResponse
from urllib.parse import urlparse
from utils.elasticsearch import client
from elasticsearch_dsl import Search
from django.urls import reverse
from utils.klaviyo import klaviyo
from organization.models import PartnerOrganization
from attachment.models import ActiveStorageAttachment, ActiveStorageBlob
import logging
import requests

logger = logging.getLogger(__name__)


def index(request):
    if request.partner:
        partner_organization = request.partner

        active_storage_attachments = ActiveStorageAttachment.objects.filter(record_type="PartnerOrganization", record_id=partner_organization.id)

        homepage_logo = None
        if partner_organization.homepage_bytescale_path is not None:
            homepage_logo = f"https://upcdn.io/FW25cG4/raw{partner_organization.homepage_bytescale_path}"
        else:
            original_homepage_logo = active_storage_attachments.filter(name="homepage_logo").first()
            if original_homepage_logo:
                homepage_logo_blob = ActiveStorageBlob.objects.filter(id=original_homepage_logo.blob_id).first()
                if homepage_logo_blob:
                    homepage_logo = f"https://upcdn.io/FW25cG4/raw/uploads/partners/{original_homepage_logo.name}-{homepage_logo_blob.id}.{homepage_logo_blob.filename.split('.')[-1]}"

        logo = None
        if partner_organization.bytescale_path is not None:
            logo = f"https://upcdn.io/FW25cG4/raw{partner_organization.bytescale_path}"
        else:
            attachment = active_storage_attachments.filter(name="logo").first()
            if attachment:
                blob = ActiveStorageBlob.objects.filter(id=attachment.blob_id).first()
                if blob:
                    logo = f"https://upcdn.io/FW25cG4/raw/uploads/partners/{attachment.name}-{blob.id}.{blob.filename.split('.')[-1]}"
        
        s = Search(using=client, index="opportunities")
        results = s.execute()

        homepage_image = None
        original_homepage_image = active_storage_attachments.filter(name="image").first()
        if original_homepage_image:
            homepage_image_blob = ActiveStorageBlob.objects.filter(id=original_homepage_image.blob_id).first()
            if homepage_image_blob:
                homepage_image = f"https://upcdn.io/FW25cG4/raw/uploads/partners/{original_homepage_image.name}-{homepage_image_blob.id}.{homepage_image_blob.filename.split('.')[-1]}"

        if not homepage_image:
            homepage_image = "/static/marketing/production/Banner-Provide-Support-Volunteers.webp"

        context = {
            "description": partner_organization.description,
            "homepage_image": homepage_image,
            "homepage_logo": homepage_logo,
            "logo": logo,
            "partner_organization": partner_organization,
            "results": results[:3],
            "name": partner_organization.name,
            "sso_enabled": partner_organization.saml_sign_in_uri is not None and partner_organization.saml_sign_in_uri != ""
        }
        
        return render(request, "marketing/partner.html", context)

    events_cache_key = "homepage_events"
    events = cache.get(events_cache_key)

    if not events:
        events = fetch_events(first=4)
        cache.set(events_cache_key, events, timeout=60 * 5)

    return render(request, "marketing/index.html", {"events": events})

def partner(request):
    s = Search(using=client, index="opportunities")
    results = s.execute()

    context = {
        "results": results[:3],
        "name": "ServiceNow"
    }

    return render(request, "marketing/partner.html", context)


def smallbusinesses(request):
    tools_and_resources = fetch_and_process_items("smallbusinesses_tools_and_resources", [
        ("resources", "virtual-volunteer-support-for-your-small-business"),
        ("posts", "how-skilled-volunteers-can-help-your-small-business"),
        ("posts", "taproot-plus-sessions-ideas-for-impactful-consultations"),
    ])
    
    case_studies = fetch_and_process_items("smallbusinesses_case_studies", [
        ("case-studies", "people-of-pro-bono-kate-holby-ajiri-tea-company"),
        ("posts", "small-business-pro-bono-in-action-two-case-studies"),
        ("case-studies", "people-of-pro-bono-mary-lyski-double-comfort-foods"),
    ])

    context = {
        "case_studies": case_studies,
        "tools_and_resources": tools_and_resources
    }

    return render(request, "marketing/give-back.html", context)


def create_klaviyo_profile(email, data):
    """
    Create or update a Klaviyo profile based on newsletter selections.
    
    Args:
        email (str): Email address for the profile
        data (dict): Form cleaned data containing newsletter checkbox fields
    """
    try:
        newsletter_select = False
        profile_data = {
            "data": {
                "type": "profile",
                "attributes": {
                    "email": email,
                    "properties": {},
                }
            }
        }

        newsletter_types = [
            'newsletter_general',
            'newsletter_nonprofit',
            'newsletter_volunteer',
            'newsletter_funder',
            'newsletter_corporate',
            'newsletter_small_business'
        ]

        for newsletter_type in newsletter_types:
            if data.get(newsletter_type):
                newsletter_select = True
                # Convert field name to property name (e.g., newsletter_general -> General)
                property_name = newsletter_type.replace('newsletter_', '').replace('_', ' ').title()
                profile_data["data"]["attributes"]["properties"][property_name] = True

        if newsletter_select:
            response = klaviyo.Profiles.create_or_update_profile(profile_data)
            klaviyo.Lists.create_list_relationships_profile('TBb5AZ', {'data': [{'type': 'profile', 'id': response.data.id}]})
            
    except Exception as e:
        logger.error(f"Error sending newsletter profile: {e}")

@require_http_methods(["POST"])
def submit_contact_form(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        # Verify Turnstile token
        token = request.POST.get('cf-turnstile-response')
        if not token:
            messages.error(request, "Please complete the captcha verification.")
            return redirect('marketing:contact')
            
        # Verify with Cloudflare
        response = requests.post('https://challenges.cloudflare.com/turnstile/v0/siteverify', data={
            'secret': '0x4AAAAAAA0yp9XbP47QFBonCrVq67rGE74',
            'response': token,
            'remoteip': request.META.get('REMOTE_ADDR')
        })
        
        if not response.json().get('success'):
            messages.error(request, "Captcha verification failed. Please try again.")
            return redirect('marketing:contact')

        data = form.cleaned_data
        inquiry_type = data['type']
        
        email_mapping = {
            'account-issue': 'help@taprootplus.org',
            'participation': 'help@taprootplus.org',
            'company-volunteering': 'advisory@taprootfoundation.org',
            'philanthropy': 'philanthropy@taprootfoundation.org',
            'press': 'marketing@taprootfoundation.org',
            'careers': 'hr@taprootfoundation.org',
            'financial': 'finance@taprootfoundation.org',
            'general': 'pr@taprootfoundation.org',
            'other': 'pr@taprootfoundation.org',
        }
        
        to_email = email_mapping.get(inquiry_type, 'pr@taprootfoundation.org')

        if settings.DEBUG:
            to_email = 'winn1231@gmail.com'
        
        try:
            subject = f"New Contact Form Submission: {inquiry_type}"
            html_content = f"""
            <h2>New Contact Form Submission</h2>
            <p><strong>Name:</strong> {data['first_name']} {data['last_name']}</p>
            <p><strong>Email:</strong> {data['email']}</p>
            <p><strong>Website:</strong> {data['website']}</p>
            <p><strong>Job Title:</strong> {data['job_title']}</p>
            <p><strong>Company:</strong> {data['company']}</p>
            <p><strong>Inquiry Type:</strong> {inquiry_type}</p>
            <p><strong>Message:</strong> {data['feedback']}</p>
            """
            
            send_email(to_email, subject, html_content)
        except Exception as e:
            logger.error(f"Error sending email: {e}")

        create_klaviyo_profile(data['email'], data)
        
        messages.success(request, "Your message has been sent successfully!")
        return redirect('marketing:contact')
    else:
        messages.error(request, "There was an error with your submission. Please try again.")
        return redirect('marketing:contact')
    

@cache_page_in_production(60 * 15)
def nonprofits(request):
    tools_and_resources = fetch_and_process_items("nonprofits_tools_and_resources", [
        ("resources", "webinar-taproot-for-nonprofits-benefits-of-partnering-with-virtual-volunteers"),
        ("resources", "building-resiliency-through-pro-bono"),
        ("resources", "webinar-volunteer-support-for-start-up-and-early-stage-nonprofits"),
    ])

    case_studies = fetch_and_process_items("nonprofits_case_studies", [
        ("case-studies", "nonprofit-raises-parkinsons-awareness-in-south-asian-communities-with-the-help-of-a-skit-and-a-taproot-volunteer"),
        ("posts", "pro-bono-in-action-braata-productions"),
        ("posts", "people-of-pro-bono-sherry-green-building-families-together"),
    ])

    context = {
        "case_studies": case_studies,
        "tools_and_resources": tools_and_resources
    }

    return render(request, "marketing/support.html", context)


@cache_page_in_production(60 * 15)
def research(request):
    page = int(request.GET.get('page', 1))
    category = request.GET.get('category', None)
    tag = request.GET.get('tag', None)

    cache_key = f"research_posts_{page}_{category}_{tag}"
    resources = cache.get(cache_key)

    if not resources:
        resources = fetch_resources({"per_page": 12, "status": "publish", "page": page, "resources_category": category, "resources_tag": tag, "resources_tag_exclude": 95})

        if not settings.DEBUG:
            cache.set(cache_key, resources, timeout=60 * 5)

    cache_key = "tools_posts_count"
    count = cache.get(cache_key)

    if not count:
        count = fetch_total_count(endpoint="resources", extra_params={"resources_category": category, "resources_tag": tag, "resources_tag_exclude": 95})

        if not settings.DEBUG:
            cache.set(cache_key, count, timeout=60 * 5)

    pagination = Paginator(resources, 12)
    pagination.count = count
    page_obj = pagination.get_page(page)

    context = {
        "posts": resources,
        "page_obj": page_obj,
        "category": int(category) if category else None,
        "tag": int(tag) if tag else None
    }

    return render(request, "marketing/research.html", context)


@cache_page_in_production(60 * 60)
def webinars(request):
    per_page = 9
    resource_tag = request.GET.get('resource_tag', None)
    category = request.GET.get('category', None)
    page = int(request.GET.get('page', 1))

    cache_key = f"webinars_{page}_{per_page}_{resource_tag}_{category}"
    items = cache.get(cache_key)

    if not items:
        items = fetch_resources({"page": page, "per_page": per_page, "resources_tag": "95", "status": "publish"})

        if not settings.DEBUG:
            cache.set(cache_key, items, timeout=60 * 5)

    cache_key = "webinars_count"
    count = cache.get(cache_key)

    if not count:
        count = fetch_total_count(endpoint="resources", extra_params={"resources_tag": "95"})

        if not settings.DEBUG:
            cache.set(cache_key, count, timeout=60 * 5)

    pagination = Paginator(items, per_page)
    pagination.count = count
    page_obj = pagination.get_page(page)


    context = {
        "items": items,
        "page_obj": page_obj,
        "resource_tag": resource_tag,
        "category": category
    }

    return render(request, "marketing/webinars.html", context)


def show_webinar(request, slug):
    webinar = fetch_webinar(slug)

    if not webinar:
        return HttpResponseNotFound("Webinar not found")
    
    if not request.path.endswith('/'):
        return HttpResponsePermanentRedirect(request.path + '/')

    context = { 
        "webinar": webinar
    }

    return render(request, "marketing/webinar/show.html", context)


def extract_slug_from_url(url: str) -> str:
    """
    Extract the slug from a WordPress URL.
    
    Args:
        url (str): The full URL, e.g. "https://taprootfoundation.org/some-post-slug/"
        
    Returns:
        str: The extracted slug
        
    Raises:
        ValueError: If the URL is invalid or empty
    """
    if not url:
        raise ValueError("URL cannot be empty")
    
    try:
        import re

        # Parse the URL
        parsed = urlparse(url)
        
        # Get the path component
        path = parsed.path.strip('/')
        
        # If path is empty, raise error
        if not path:
            raise ValueError("No slug found in URL")
            
        # Get the last component of the path (the slug)
        slug = path.split('/')[-1]
        
        # Remove any trailing elements like "/" or numbers
        slug = re.sub(r'[\d/]+$', '', slug).rstrip('-')
        
        return slug
        
    except Exception as e:
        raise ValueError(f"Failed to extract slug from URL: {str(e)}")


def search(request):
    results = []
    per_page = 10
    page = int(request.GET.get('page', 1))
    query = request.GET.get('q', "")
    context = {"query": query, "results": []}

    count = fetch_total_count(endpoint="search", extra_params={"search": query})
    
    cache_key = f"search_results_{query}_{page}"
    results = cache.get(cache_key)
    
    if not results:
        results = fetch("search", {"search": query, "page": page, "per_page": per_page, "status": "publish"})
        
        if not settings.DEBUG:
            cache.set(cache_key, results, timeout=60 * 15)  # Cache for 15 minutes

    pagination = Paginator(results, per_page)
    pagination.count = count
    page_obj = pagination.get_page(page)

    context["page_obj"] = page_obj
    context["query"] = query
        
    for result in results:
        slug = extract_slug_from_url(result["url"])
        if result["subtype"] == "webinar":
            result["url"] = f"/webinars/{slug}"
            result["subtype_readable"] = "Webinar"
        elif result["subtype"] == "case-study":
            result["url"] = f"/success-stories/{slug}"
            result["subtype_readable"] = "Case Study"
        elif result["subtype"] == "post":
            result["url"] = f"/blog/{slug}"
            result["subtype_readable"] = "Blog"
        elif result["subtype"] == "resources":
            result["url"] = f"/tools/{slug}"
            result["subtype_readable"] = "Tool"
        elif result["subtype"] == "events":
            result["url"] = f"/events/{slug}"
            result["subtype_readable"] = "Event"
        else:
            result["url"] = f"/blog/{slug}"
            result["subtype_readable"] = "Blog"
            
    context["results"] = results
    if request.headers.get("X-React-Ajax"):
        return JsonResponse(context)

    return render(request, "marketing/search.html", context)


def board(request):
    return render(request, "marketing/board.html")


def financials(request):
    return render(request, "marketing/financials.html")


@cache_page_in_production(60 * 15)
def resources(request):
    context_cache_key = "resources_context"
    context = cache.get(context_cache_key)

    if not context:
        blog_posts = fetch_posts(page=1, per_page=3)
        events = fetch_events(first=3)
        case_studies = fetch_case_studies(per_page=3)
        tools_and_resources = fetch_resources({"per_page": 3, "resources_tag": 65, "status": "publish"})
        webinars = fetch_resources({"per_page": 3, "resources_tag": 95, "status": "publish"})

        for resource in tools_and_resources:
            resource["endpoint"] = "resources"

        for case_study in case_studies:
            case_study["endpoint"] = "case-studies"

        context = {
            "blog_posts": blog_posts,
            "events": events,
            "case_studies": case_studies,
            "tools_and_resources": tools_and_resources,
            "webinars": webinars,
        }

        if not settings.DEBUG:
            cache.set(context_cache_key, context, timeout=60 * 5)

    return render(request, "marketing/resources.html", context)


def show_resource(request, slug):
    resource = fetch_resource(slug)

    if not resource:
        return HttpResponseNotFound("Resource not found")
    
    if not request.path.endswith('/'):
        return HttpResponsePermanentRedirect(request.path + '/')
    
    # Get content from rendered version since raw isn't available
    content = resource.get("content_raw", "")
    
    # Extract PDF URL from content between cbdgc-form tags
    import re
    pdf_url = None
    
    content_rendered = resource.get("content", "")
    has_download_section = "download-section" in content_rendered

    form = None

    if has_download_section:
        if request.method == "POST":
            form = GatedContentForm(request.POST)
            if form.is_valid():
                form_content_match = re.search(r'\[cbdgc-form[^\]]*\](.*?)\[/cbdgc-form\]', content, re.DOTALL | re.IGNORECASE)
                if form_content_match:
                    form_content = form_content_match.group(1)
                    # Look for href with PDF extension
                    pdf_match = re.search(r'href=["\'](https?://[^"\'\s]+?\.pdf)["\']', form_content, re.IGNORECASE)
                    if pdf_match:
                        pdf_url = pdf_match.group(1)

                create_klaviyo_profile(form.cleaned_data.get("email"), form.cleaned_data)

                if pdf_url:
                    event_data = {
                        "data": {
                            "type": "event",
                            "attributes": {
                                "profile": {
                                    "email": form.cleaned_data.get("email")
                                },
                                "metric": {
                                    "name": "GatedContentDownload"
                                },
                                "properties": {
                                    "content_url": pdf_url
                                }
                            }
                        }
                    }

                    try:
                        klaviyo.Events.create_event(event_data)
                    except Exception as e:
                        print(e)
        else:
            form = GatedContentForm()
    
    context = {
        "resource": resource,
        "form": form,
        "pdf_url": pdf_url,
    }

    return render(request, "marketing/resource/show.html", context)


def press(request):
    return render(request, "marketing/press.html")

@cache_page_in_production(60 * 60)
def grantmakers(request):
    tools_and_resources = fetch_and_process_items("grantmakers_tools_and_resources", [
        ("resources", "its-not-all-about-us-re-orienting-the-language-and-power-in-philanthropy"),
        ("posts", "next-gen-philanthropy-modern-giving-through-pro-bono"),
        ("resources", "webinar-grants-101-plan-your-grants-calendar-to-build-long-term-funding-relationships"),
    ])

    case_studies = fetch_and_process_items("grantmakers_case_studies", [
        ("posts", "innovations-in-grantee-support-venture-philanthropy-and-skills-based-volunteering"),
        ("case-studies", "people-of-pro-bono-tamanna-vaswani-bigs-littles-nyc-mentoring"),
        ("case-studies", "macquarie-group-building-modern-day-leadership-through-pro-bono"),
    ])

    context = {"case_studies": case_studies, "tools_and_resources": tools_and_resources}

    return render(request, "marketing/grantmakers.html", context)


def terms(request):
    return render(request, "marketing/terms.html")


def privacy(request):
    return render(request, "marketing/privacy.html")


def about(request):
    return render(request, "marketing/about.html")

def careers(request):
    return render(request, "marketing/careers.html")

def build_program(request):
    return render(request, "marketing/build-program.html")

@cache_page_in_production(60 * 60)
def success_stories(request):
    per_page = 12
    page = int(request.GET.get('page', 1))
    case_study_category = request.GET.get('case_study_category', None)
    casestudy_tag = request.GET.get('casestudy_tag', None)

    cache_key = f"case_study_count_{case_study_category}_{casestudy_tag}"
    count = cache.get(cache_key)

    if not count:
        count = fetch_total_count(endpoint="case-studies", category=case_study_category, tag=casestudy_tag)

        if not settings.DEBUG:
            cache.set(cache_key, count, timeout=60 * 5)

    cache_key = f"case_studies_{page}_{per_page}_{case_study_category}_{casestudy_tag}"
    case_studies = cache.get(cache_key)

    if not case_studies:
        case_studies = fetch_case_studies(case_study_category, casestudy_tag, page, per_page)

        if not settings.DEBUG:
            cache.set(cache_key, case_studies, timeout=60 * 5)

    pagination = Paginator(case_studies, per_page)
    pagination.count = count
    page_obj = pagination.get_page(page)

    context = {
        "case_studies": case_studies,
        "page_obj": page_obj,
        "case_study_category": case_study_category,
        "casestudy_tags": fetch_casestudy_tags(),
        "casestudy_tag": int(casestudy_tag) if casestudy_tag else None
    }

    return render(request, "marketing/success-stories.html", context)


@cache_page_in_production(60 * 60)
def success_story(request, slug):
    case_study = fetch_case_study(slug)

    return render(request, "marketing/case-study/show.html", {"case_study": case_study})


def contact(request):
    form = ContactForm()
    return render(request, "marketing/contact.html", {"form": form})

def newsletter_signup(request):
    return render(request, "marketing/newsletter-signup.html")

def team(request):
    return render(request, "marketing/team.html")

def partners(request):
    return render(request, "marketing/partners.html")

def get_started(request):
    return render(request, "marketing/get-started.html")

def get_started_volunteer(request):
    return render(request, "marketing/get-started-volunteer.html")

def get_started_company(request):
    return render(request, "marketing/get-started-company.html")

def get_started_grantmaker(request):
    return render(request, "marketing/get-started-grantmaker.html")

def get_started_small_business(request):
    return render(request, "marketing/get-started-small-business.html")

def faq(request):
    category = request.GET.get('category', None)
    cache_key = f"faq_count_{category}"
    faqs = cache.get(cache_key)

    if not faqs:
        params = {'status': 'publish'}
        if category:
            params['faq_categories'] = category
            params['per_page'] = 100

        faqs = fetch_faqs(params)

        if not settings.DEBUG:
            cache.set(cache_key, faqs, timeout=60 * 5)

    context = {
        "category": int(category) if category else None,
        "faqs": faqs
    }

    return render(request, "marketing/faq.html", context)


@cache_page_in_production(60 * 60)
def finance(request):
    cache_key = "finance_events"
    events = cache.get(cache_key)

    if not events:
        events = fetch_events(first=2)

        if not settings.DEBUG:
            cache.set(cache_key, events, timeout=60 * 5)

    case_studies = fetch_and_process_items("finance_case_studies", [
        ("case-studies", "gloria-liu-from-volunteer-to-board-member/"),
        ("posts", "rebirth-empowerment-education"),
        ("case-studies", "people-of-pro-bono-chris-bzdon-child-care-resource-referral"),
    ])

    resources = fetch_and_process_items("finance_resources", [
        ("posts", "resiliency-pro-bono-project-highlight-finance-strategy"),
        ("posts", "5-ways-skilled-volunteers-can-boost-your-nonprofit-startup"),
        ("resources", "pro-bono-project-guide-workforce-development-edition"),
    ])

    context = {
        "case_studies": case_studies,
        "events": events,
        "resources": resources,
    }

    return render(request, "marketing/finance.html", context)


def business_plan(request):
    case_studies = fetch_and_process_items("business_planning_case_studies", [
        ("case-studies", "people-of-pro-bono-anne-holcomb-unity-parenting-and-counseling"),
        ("case-studies", "people-of-pro-bono-sherry-green-building-families-together"),
        ("case-studies", "people-of-pro-bono-michele-simos-the-dignity-institute"),
    ])

    resources = fetch_and_process_items("business_planning_resources", [
        ("resources", "volunteer-support-for-nonprofit-strategic-planning"),
        ("posts", "power-up-your-holiday-fundraising-campaign-with-skilled-volunteers"),
        ("resources", "webinar-fuel-your-fundraising-with-volunteer-support-2")
    ])

    context = {
        "case_studies": case_studies,
        "resources": resources
    }

    return render(request, "marketing/business-planning.html", context)


def fetch_and_process_items(cache_key, endpoint_slugs):
    items = cache.get(cache_key, [])
    
    if not items:
        for endpoint, slug in endpoint_slugs:
            response = fetch(endpoint, {"slug": slug})

            if len(response) > 0:
                featured_image = get_featured_image(response[0])

                items.append({
                    "title": response[0]["title"]["rendered"],
                    "slug": response[0]["slug"],
                    "excerpt": response[0]["excerpt"]["rendered"],
                    "featured_image": featured_image,
                    "endpoint": endpoint,
                })

        if not settings.DEBUG:
            cache.set(cache_key, items, timeout=60 * 5)

    return items


def get_featured_image(item):
    if "acf" in item and "featured_image" in item["acf"] and "url" in item["acf"]["featured_image"]:
        return item["acf"]["featured_image"]["url"]
    elif "acf" in item and "hero_image" in item["acf"] and "url" in item["acf"]["hero_image"]:
        return item["acf"]["hero_image"]["url"]

    return None


def design_creative(request):
    case_studies = fetch_and_process_items("design_creative_case_studies", [
        ("case-studies", "people-of-pro-bono-tamanna-vaswani-bigs-littles-nyc-mentoring"),
        ("case-studies", "people-of-pro-bono-don-mulkey"),
        ("case-studies", "connecting-passion-to-purpose-through-pro-bono-service"),
    ])

    resources = fetch_and_process_items("design_creative_resources", [
        ("resources", "common-pro-bono-projects-catalog-fundraising-edition"),
        ("posts", "the-fastest-way-to-connect-your-nonprofit-with-volunteers"),
        ("resources", "webinar-building-a-website-with-pro-bono-support"),
    ])

    context = {
        "case_studies": case_studies,
        "resources": resources
    }

    return render(request, "marketing/design-creative.html", context)

def leadership(request):
    case_studies = fetch_and_process_items("leadership_case_studies", [
        ("case-studies", "people-of-pro-bono-stephanie-wilding-chicago-family-health-center"),
        ("case-studies", "people-of-pro-bono-amy-elrod-lahti"),
        ("case-studies", "accelerating-change-patachou-foundation-3"),
    ])

    resources = fetch_and_process_items("leadership_resources", [
        ("resources", "webinar-a-deep-dive-on-using-hr-pro-bono"),
        ("posts", "taproot-plus-sessions-ideas-for-impactful-consultations"),
        ("resources", "webinar-tapping-into-under-utilized-volunteer-skills"),
    ])

    context = {
        "case_studies": case_studies,
        "resources": resources
    }

    return render(request, "marketing/hr-leadership.html", context)

def information_technology(request):
    case_studies = fetch_and_process_items("information_technology_case_studies", [
        ("case-studies", "people-of-pro-bono-louis-rodriguez-step-up-for-better-living"),
        ("posts", "women-helping-women-in-the-workforce-together-we-bakes-recipe-for-success"),
        ("case-studies", "people-of-pro-bono-tola-begbaaji"),
    ])

    resources = fetch_and_process_items("information_technology_resources", [
        ("resources", "building-resiliency-through-pro-bono"),
        ("resources", "webinar-tapping-into-under-utilized-volunteer-skills"),
        ("resources", "pro-bono-project-guide-workforce-development-edition"),
    ])

    context = {
        "case_studies": case_studies,
        "resources": resources
    }

    return render(request, "marketing/information-technology.html", context)

def marketing_communication(request):
    case_studies = fetch_and_process_items("marketing_communication_case_studies", [
        ("posts", "pro-bono-in-action-braata-productions"),
        ("posts", "pro-bono-in-action-junior-achievement-of-northern-california"),
        ("case-studies", "people-of-pro-bono-brian-bollinger-friends-of-refugees"),
    ])

    resources = fetch_and_process_items("marketing_communication_resources", [
        ("resources", "webinar-volunteer-support-for-your-2024-marketing-plan"),
        ("posts", "fundraising-pro-bono-highlight-photography-and-videography"),
        ("resources", "taproot-panel-a-conversation-with-experienced-marketing-volunteers"),
    ])

    context = {
        "case_studies": case_studies,
        "resources": resources
    }

    return render(request, "marketing/marketing-communication.html", context)

def operation_analytics(request):
    case_studies = fetch_and_process_items("operation_analytics_case_studies", [
        ("posts", "haiti-now-changing-communities-through-donated-time-and-kindness"),
        ("case-studies", "accelerating-change-lakeview-pantry"),
        ("case-studies", "people-of-pro-bono-lan-jensen-adaptable-security"),
    ])

    resources = fetch_and_process_items("operation_analytics_resources", [
        ("posts", "skilled-volunteers-can-help-your-nonprofit-with-these-overlooked-but-crucial-tasks"),
        ("resources", "webinar-volunteer-support-for-start-up-and-early-stage-nonprofits"),
        ("resources", "webinar-tapping-into-under-utilized-volunteer-skills"),
    ])

    context = {
        "case_studies": case_studies,
        "resources": resources
    }

    return render(request, "marketing/operation-analytics.html", context)

def software_engineering(request):
    case_studies = fetch_and_process_items("software_engineering_case_studies", [
        ("case-studies", "people-of-pro-bono-mary-lyski-double-comfort-foods"),
        ("case-studies", "people-of-pro-bono-lan-jensen-adaptable-security"),
        ("posts", "education-anywhere-how-rumie-is-using-pro-bono-to-cross-the-digital-divide"),
    ])

    resources = fetch_and_process_items("software_engineering_resources", [
        ("resources", "webinar-building-a-website-with-pro-bono-support"),
        ("resources", "what-your-nonprofit-website-needs"),
        ("posts", "pro-bono-requests-made-simpler"),
    ])

    context = {
        "case_studies": case_studies,
        "resources": resources
    }

    return render(request, "marketing/software-engineering.html", context)

def writing(request):
    case_studies = fetch_and_process_items("writing_case_studies", [
        ("case-studies", "nonprofit-raises-parkinsons-awareness-in-south-asian-communities-with-the-help-of-a-skit-and-a-taproot-volunteer"),
        ("posts", "pro-bono-in-action-braata-productions"),
        ("case-studies", "people-of-pro-bono-traci-failla"),
    ])

    resources = fetch_and_process_items("writing_resources", [
        ("resources", "webinar-volunteer-support-for-your-2024-marketing-plan"),
        ("resources", "common-pro-bono-projects-catalog"),
        ("resources", "webinar-fuel-your-fundraising-with-volunteer-support-2"),
    ])

    context = {
        "case_studies": case_studies,
        "resources": resources
    }

    return render(request, "marketing/writing.html", context)

def refer_a_friend(request, user_id):
    return redirect(reverse('marketing:taproot_plus'))


def taproot_plus(request):
    return render(request, "marketing/taproot-plus.html")

def newsletter(request):
    if request.method == "POST":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            create_klaviyo_profile(form.cleaned_data['email'], form.cleaned_data)
            message = "Thank you for signing up for our newsletter!"
            messages.success(request, message)
    else:
        form = NewsletterForm()

    context = {
        "form": form
    }

    return render(request, "marketing/newsletter.html", context)


@cache_page_in_production(60 * 15)
def companies(request):
    tools_and_resources = fetch_and_process_items("companies_tools_and_resources", [
        ("posts", "building-your-companys-brand-through-skills-based-volunteering-programs"),
        ("posts", "new-resource-pro-bono-as-a-people-strategy"),
        ("resources", "talent-development-csr-a-game-changing-partnership-for-impact"),
    ])
    
    case_studies = fetch_and_process_items("companies_case_studies", [
        ("case-studies", "impact-at-scale-a-blueprint-for-global-skills-based-volunteering"),
        ("case-studies", "the-equity-and-advancement-initiative-advancing-social-equity-through-corporate-pro-bono-at-adobe"),
        ("case-studies", "royal-bank-of-canada-empowers-employees-to-make-a-difference-through-skills-based-volunteering"),
    ])

    context = {
        "case_studies": case_studies,
        "tools_and_resources": tools_and_resources
    }

    return render(request, "marketing/companies.html", context)

def volunteers(request):
    tools_and_resources = fetch_and_process_items("volunteers_tools_and_resources", [
        ("resources", "build-your-resume-by-donating-time-talent-to-nonprofits"),
        ("resources", "skilled-volunteer-panel"),
        ("resources", "pro-bono-valuation"),
    ])

    case_studies = fetch_and_process_items("volunteers_case_studies", [
        ("case-studies", "connecting-passion-to-purpose-through-pro-bono-service"),
        ("case-studies", "gloria-liu-from-volunteer-to-board-member"),
        ("case-studies", "people-of-pro-bono-hema-kumar"),
    ])

    context = {
        "case_studies": case_studies,
        "tools_and_resources": tools_and_resources
    }

    return render(request, "marketing/volunteers.html", context)

def support_taproot(request):
    return render(request, "marketing/support-taproot.html")

def deia(request):
    return render(request, "marketing/deia.html")




