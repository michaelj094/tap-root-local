import requests
from datetime import datetime
from django.conf import settings

def get_nested_field(data, field_path, default=None):
    """Retrieve a nested field from a dictionary using a dot-separated path."""
    keys = field_path.split('.')
    for key in keys:
        if isinstance(data, dict) and key in data:
            data = data[key]
        else:
            return default
    return data

def format_date(date_str, input_format='%Y-%m-%dT%H:%M:%S', output_format='%B %d, %Y'):
    """Format a date string into a more readable format."""
    try:
        return datetime.strptime(date_str, input_format).strftime(output_format)
    except ValueError:
        return date_str

def get_featured_image(data, image_field_paths):
    """Get the featured image URL from nested fields."""
    for path in image_field_paths:
        image_url = get_nested_field(data, path)
        if image_url:
            return image_url
    return None

def fetch(endpoint, params=None):
    wp_api_url = f"{settings.WP_API_URL}/wp-json/wp/v2/{endpoint}"
    try:
        response = requests.get(wp_api_url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching {endpoint}: {e}")
        return []

def fetch_and_process_single_item(endpoint, params, process_function):
    """Fetch data from an endpoint and process the first item."""
    items = fetch(endpoint, params)
    if not items:
        return None
    return process_function(items[0])

def fetch_and_process_multiple_items(endpoint, params, process_function):
    """Fetch data from an endpoint and process all items."""
    items = fetch(endpoint, params)
    return [process_function(item) for item in items]

def process_post_data(post, include_images=True):
    featured_image = None
    if include_images:
        featured_image = get_featured_image(post, ['acf.hero_image.url'])
    return {
        'id': post['id'],
        'title': post['title']['rendered'],
        'slug': post['slug'],
        'date': post['date'],
        'formatted_date': format_date(post['date']),
        'content': post['content']['rendered'],
        'excerpt': post['excerpt']['rendered'],
        'status': post['status'],
        'featured_image': featured_image,
        'category_names': post.get('category_names', [])
    }

def process_faq_data(faq):
    return {
        'id': faq['id'],
        'slug': faq['slug'],
        'question': faq['title']['rendered'],
        'answer': faq['content']['rendered'],
    }

def process_resource_data(resource, include_images=True):
    featured_image = None
    if include_images:
        featured_image = get_featured_image(resource, ['acf.featured_image.sizes.large'])
    return {
        'id': resource['id'],
        'title': resource['title']['rendered'],
        'slug': resource['slug'],
        'date': resource['date'],
        'formatted_date': format_date(resource['date']),
        'content': resource['content']['rendered'],
        'content_raw': resource['content_raw'],
        'excerpt': resource['excerpt']['rendered'],
        'featured_image': featured_image,
    }

def process_webinar_data(webinar, include_images=True):
    featured_image = None
    if include_images:
        featured_image = get_featured_image(webinar, ['acf.featured_image.url', 'acf.thumbnail_image.url'])
    return {
        'id': webinar['id'],
        'title': webinar['title']['rendered'],
        'content': webinar['content']['rendered'],
        'slug': webinar['slug'],
        'date': webinar['date'],
        'formatted_date': format_date(webinar['date']),
        'link': webinar['link'],
        'excerpt': webinar['excerpt']['rendered'],
        'featured_image': featured_image,
    }

def process_case_study_data(case_study):
    featured_image = get_featured_image(case_study, ['acf.featured_image.url'])
    og_image = get_nested_field(case_study, 'yoast_head_json.og_image.0.url')
    return {
        "id": case_study["id"],
        "title": case_study["title"]["rendered"],
        "date": case_study["date"],
        "slug": case_study["slug"],
        "featured_image": featured_image,
        "og_image": og_image,
        "excerpt": case_study["excerpt"]["rendered"],
        "link": case_study["link"],
        "content": case_study["content"]["rendered"]
    }

def process_event_data(event):
    custom_date = get_nested_field(event, 'acf.date')
    formatted_custom_date = format_date(custom_date, input_format='%Y%m%d') if custom_date else None
    return {
        'id': event['id'],
        'title': event['title']['rendered'],
        'date': event['date'],
        'formatted_date': formatted_custom_date or format_date(event['date']),
        'link': event['link'],
        'excerpt': event['excerpt']['rendered'],
        'content': event['content']['rendered'],
        'custom_date': custom_date,
        'custom_time': get_nested_field(event, 'acf.time'),
        'custom_location': get_nested_field(event, 'acf.location'),
        'slug': event['slug'],
    }

def process_tag_data(tag):
    return {
        "id": tag["id"],
        "name": tag["name"],
        "slug": tag["slug"],
        "count": tag["count"]
    }

def fetch_post(slug, include_images=True):
    return fetch_and_process_single_item(
        'posts',
        {'slug': slug},
        lambda post: process_post_data(post, include_images=include_images)
    )

def fetch_resource(slug, include_images=True):
    return fetch_and_process_single_item(
        'resources',
        {'slug': slug, '_embed': True, '1': '1'},
        lambda resource: process_resource_data(resource, include_images=include_images)
    )

def fetch_webinar(slug, include_images=True):
    return fetch_and_process_single_item(
        'resources?tag=Webinars',
        {'slug': slug},
        lambda webinar: process_webinar_data(webinar, include_images=include_images)
    )

def fetch_webinars(per_page=9, page=1, include_images=True, resource_tag=None, category=None):
    params = {'per_page': per_page, 'page': page}
    if resource_tag:
        params['resource_tag'] = resource_tag
    if category:
        params['category'] = category
    endpoint = 'resources?tag=Webinar'
    return fetch_and_process_multiple_items(
        endpoint,
        params,
        lambda webinar: process_webinar_data(webinar, include_images=include_images)
    )

def fetch_casestudy_tags():
    tags = fetch('casestudy_tag', {'per_page': 100})
    return [process_tag_data(tag) for tag in tags]

def fetch_case_study(slug):
    return fetch_and_process_single_item(
        'case-studies',
        {'slug': slug},
        process_case_study_data
    )

def fetch_case_studies(case_study_category=None, casestudy_tag=None, page=1, per_page=100):
    params = {
        "status": "publish",
        "per_page": per_page,
        "page": page
    }
    if case_study_category:
        params['case_study_category'] = case_study_category
    if casestudy_tag:
        params['casestudy_tag'] = casestudy_tag
    return fetch_and_process_multiple_items(
        'case-studies',
        params,
        process_case_study_data
    )

def fetch_faqs(params):
    return fetch_and_process_multiple_items(
        'faqs',
        params,
        process_faq_data
    )

def fetch_resources(params):
    return fetch_and_process_multiple_items(
        'resources',
        params,
        process_resource_data
    )

def fetch_events(first=2, slug=None, category=None):
    params = {
        'per_page': first,
        'orderby': 'date',
        'order': 'desc',
    }
    if slug:
        params['slug'] = slug
    if category:
        params['events_categories'] = category
    return fetch_and_process_multiple_items(
        'events',
        params,
        process_event_data
    )

def process_category_data(category):
    return {
        "id": category["id"],
        "name": category["name"],
        "slug": category["slug"],
        "count": category["count"]
    }


def fetch_categories():
    categories = fetch_and_process_multiple_items(
        'categories',
        {'per_page': 100},
        process_category_data
    )

    ommitted_names = ['Corporate', 'Nonprofit', 'Grantmaker', 'Small Business', 'All']

    return [category for category in categories if category['name'] not in ommitted_names and category['count'] > 0]


def fetch_total_count(endpoint = "posts", category=None, tag=None, extra_params=None):
    params = {
        '_fields': 'id',
        'status': 'publish',
        'type': 'post'
    }

    if extra_params:
        params.update(extra_params)

    if category:
        params['categories'] = category

    if tag:
        params['tag'] = tag

    wp_api_url = f"{settings.WP_API_URL}/wp-json/wp/v2/{endpoint}"
    try:
        response = requests.get(wp_api_url, params=params)
        response.raise_for_status()
        return int(response.headers.get('X-WP-Total', 0))
    except requests.RequestException as e:
        print(f"Error fetching {endpoint}: {e}")
        return 0


def fetch_posts(per_page=12, page=1, after=None, category=None):
    params = {
        'page': page,
        'per_page': per_page,
        'orderby': 'date',
        'order': 'desc',
        'status': 'publish',
        'type': 'post'
    }
    if after:
        params['after'] = after
    if category:
        params['categories'] = category
    return fetch_and_process_multiple_items(
        'posts',
        params,
        process_post_data
    )
