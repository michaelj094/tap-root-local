from django.shortcuts import render
from user_profile.models import ProfileCategory, ProfileCategoryType
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.template import loader
from django.urls import reverse
from utils.elasticsearch import client
from elasticsearch_dsl import Search
from urllib.parse import urlencode
from django.shortcuts import render
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.template import loader
from django.urls import reverse
from user_profile.models import ProfileCategory, ProfileCategoryType
from utils.elasticsearch import client
from elasticsearch_dsl import Search

def index(request):
    PER_PAGE = 12

    organization_id = request.GET.get('organization_id', None)
    sort = request.GET.get('sort', 'desc')
    search = request.GET.get('search', '')
    cause = request.GET.get('cause', None)
    skill = request.GET.get('skill', '')
    time_commitment = request.GET.get('time_commitment', "")
    organization_type = request.GET.get('organization_type', "")
    page_number = int(request.GET.get('page', 1))
    skills = request.GET.getlist('skills')

    # Create base Elasticsearch query
    s = Search(using=client, index="opportunities")

    # Apply filters
    if search:
        s = s.query("multi_match", query=search, fields=["title", "description", "short_description", "needs", "organization_name"])

    if organization_id is not None:
        s = s.filter("term", organization_id=int(organization_id))

    if cause:
        s = s.filter("term", cause_root_id=int(cause))

    if skills:
        s = s.filter("terms", category_group_slug=skills)

    if organization_type:
        is_business = organization_type == 'small-business'
        s = s.filter("term", is_business=is_business)

    if time_commitment == 'project':
        s = s.filter("term", type="project")
    elif time_commitment == 'session':
        s = s.filter("term", type="session")

    # Apply sorting
    if sort == 'desc':
        s = s.sort("-created_at")
    else:
        s = s.sort("created_at")

    # Execute search and paginate results
    start = (page_number - 1) * PER_PAGE
    end = start + PER_PAGE
    response = s[start:end].execute()

    # Use the Elasticsearch results directly
    formatted_results = [hit.to_dict() for hit in response]

    # Create a Paginator object
    total_results = response.hits.total.value
    paginator = Paginator(range(total_results), PER_PAGE)
    page_obj = paginator.get_page(page_number)

    page_skills = [
        {"group_slug": "accounting", "name": "Accounting & Finance"},
        {"group_slug": "business", "name": "Business Development & Planning"},
        {"group_slug": "design", "name": "Design & Creative"},
        {"group_slug": "hr", "name": "HR & Leadership Development"},
        {"group_slug": "it", "name": "Information Technology"},
        {"group_slug": "marketing", "name": "Marketing & Communications"},
        {"group_slug": "sales", "name": "Operations & Analytics"},
        {"group_slug": "engineering", "name": "Software Engineering"},
        {"group_slug": "writing", "name": "Writing"},
    ]

    context = {
        "page_skills": page_skills,
        "skills": skills,
        "skill": skill,
        "time_commitment": time_commitment,
        "organization_type": organization_type,
        "causes": ProfileCategory.objects.filter(type=ProfileCategoryType.CAUSE.value, parent=None),
        "search": search,
        "sort": sort,
        "cause": int(cause) if cause else None,
        "results": formatted_results,
        "current_page": page_obj.number,
        "total_pages": paginator.num_pages,
        "total_results": total_results,
        "page_obj": page_obj,
    }

    # Prepare the query parameters
    query_params = {
        'page': page_obj.number,
        'time_commitment': time_commitment,
        'organization_type': organization_type,
        'cause': cause,
        'search': search,
        'sort': sort,
    }
    
    # Only add non-empty parameters
    query_params = {k: v for k, v in query_params.items() if v}
    
    # Add skills as multiple parameters if present
    if skills:
        query_params['skills'] = skills

    # Encode the query parameters
    encoded_params = urlencode(query_params, doseq=True)

    if 'HX-Request' in request.headers:
        template = loader.get_template("opportunity/index.html")
        content = template.render(context, request)
        response = HttpResponse(content)
        response['HX-Replace-Url'] = reverse('opportunity:index') + f"?{encoded_params}"
        return response
    else:
        return render(request, "opportunity/index.html", context)