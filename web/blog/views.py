from django.shortcuts import render
from django.http import HttpResponseNotFound
from .wordpress_service import fetch_posts, fetch_post, fetch_categories, fetch_total_count
from datetime import datetime
from django.core.paginator import Paginator
from django.conf import settings
from django.core.cache import cache


def index(request):
    per_page = 12
    page = request.GET.get('page', 1)
    category = request.GET.get('category', None)

    cache_key = f"all_posts_{category}"
    total_count = cache.get(cache_key, [])

    if not total_count:
        total_count = fetch_total_count(category=category)

        if not settings.DEBUG:
            cache.set(cache_key, total_count, timeout=60 * 5)

    cache_key = f"posts_{page}_{per_page}_{category}"
    posts = cache.get(cache_key)

    if not posts:
        posts = fetch_posts(page=page, per_page=per_page, category=category)

        if not settings.DEBUG:
            cache.set(cache_key, posts, timeout=60 * 5)

    paginator = Paginator(posts, per_page)
    paginator.count = total_count
    page_obj = paginator.get_page(page)

    for post in posts:
        date_obj = datetime.strptime(post['date'], '%Y-%m-%dT%H:%M:%S')
        post['date'] = date_obj.strftime("%B %d, %Y")

    categories = fetch_categories()

    context = {
        "posts": posts[:per_page],
        "page_obj": page_obj,
        "categories": categories,
        "category": int(category) if category else None
    }

    return render(request, "blog/index.html", context)


def show(request, slug):
    post = fetch_post(slug, include_images=True)

    if not post:
        return HttpResponseNotFound("Post not found")
    
    date_obj = datetime.strptime(post['date'], '%Y-%m-%dT%H:%M:%S')
    post['date'] = date_obj.strftime("%B %d, %Y")

    recommended_posts = fetch_posts(per_page=2, page=4)

    context = {
        "post": post,
        "recommended_posts": recommended_posts
    }
    
    return render(request, "blog/show.html", context)
