from django.core.management.base import BaseCommand
from project.models import Project
from session.models import Session


class Command(BaseCommand):
    help = "Partially clears and then seeds the database"

    def handle(self, *args, **options):
        import random

        Project.objects.all().delete()
        Session.objects.all().delete()

        descriptions = [
            "Video Editing for Parkinson's Education Initiative",
            "Google Ads Optimization",
            "Board Recruitment Recommendations: Expanding Board Diversity",
            "Review 2023 Books and File Postcard Return",
            "Grant Proposal Review & Opportunity Research",
            "QuickBooks Efficiency Recommendations",
            "Logo Redesign for Arts Nonprofit",
            "Photography Editing Support",
            "SEO Audit & Recommendations",
        ]

        model_choices = [Project, Session]

        for description in descriptions:
            Model = random.choice(model_choices)

            item = Model()
            item.description = description
            item.state = "IL"
            item.project_category_id = 0

            if isinstance(item, Project):
                item.project_inquiries_count = 0
                item.timeline = 0
            elif isinstance(item, Session):
                item.session_inquiries_count = 0
                item.nonprofit_id = 0
                item.organization_id = 0

            item.save()

            self.stdout.write(
                self.style.SUCCESS(f"Successfully created {item.description}")
            )
