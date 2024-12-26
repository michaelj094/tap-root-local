from django.core.management.base import BaseCommand
from blog.wordpress_service import fetch_posts, fetch_total_count
from math import ceil
import pprint

class Command(BaseCommand):
    help = 'Generates a static map of WordPress post redirects'

    def handle(self, *args, **options):
        # Fetch posts
        total_count = fetch_total_count(endpoint="posts")
        per_page = 100  # WordPress max per page
        total_pages = ceil(total_count / per_page)

        redirect_map = {}
        for page in range(1, total_pages + 1):
            posts = fetch_posts(page=page, per_page=per_page)
            for post in posts:
                formatted_slug = f"{post['slug']}/"
                redirect_map[formatted_slug] = f"/blog/{formatted_slug}"

        # Clear the progress line
        self.stdout.write('\n')
        
        # Print the final complete map
        self.stdout.write('REDIRECTS = ' + pprint.pformat(redirect_map, indent=4))
