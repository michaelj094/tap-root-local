from django.core.management.base import BaseCommand
from project.models import VolunteerSkill, VolunteerSkillCategory

SKILLS_DATA = {
    "Accounting & Finance": [
        "Accounting",
        "Budgeting",
        "Cash Flow Forecasting",
        "Cost Analysis",
        "CPA",
        "Financial Analysis",
        "Financial Audit",
        "QuickBooks",
    ],
    "Business Planning & Development": [
        "Business Analysis",
        "Business Development",
        "Business Planning",
        "Competitive Analysis",
        "E-commerce",
        "Entrepreneurship",
        "Fundraising",
        "Market Research",
        "Program Design",
        "Sales",
        "Stakeholder Research",
        "Strategic Analysis",
        "Supply Chain",
    ],
    "Design & Creative": [
        "Adobe Creative Cloud",
        "Animation",
        "Canva",
        "Graphic Design",
        "Photography",
        "Print Design",
        "Sound Production",
        "User Experience Design",
        "User Interface Design",
        "Videography",
        "Video Production",
    ],
    "HR & Leadership Development": [
        "Board Development",
        "Board Governance",
        "Change Management",
        "Crisis Management",
        "Diversity, Equity, Inclusion, Accessibility, and Belonging (DEIAB)",
        "Executive Coaching",
        "HR Information Systems",
        "HR Management",
        "Internal Communications",
        "Nonprofit Management",
        "Performance Management",
        "Recruiting",
        "Training and Development",
        "Transition Planning",
        "Volunteer Management",
    ],
    "Information Technology": [
        "CRM",
        "Database Administration",
        "FileMaker",
        "HubSpot",
        "Information Architecture",
        "Learning Management Systems",
        "Microsoft Power BI",
        "Network Administration",
        "Database Configuration",
        "QA Testing",
        "Salesforce",
        "System Administration",
    ],
    "Marketing & Communications": [
        "Advertising",
        "Brand Strategy",
        "Communications",
        "Content Management",
        "Email Marketing",
        "Event Planning",
        "Google AdWords",
        "Google Analytics",
        "Marketing Management",
        "Marketing Strategy",
        "Media Relations",
        "Public Relations",
        "Search Engine Optimization (SEO)",
        "Social Media Marketing",
    ],
    "Operations & Analytics": [
        "AI/Machine Learning",
        "Analytics",
        "Customer Service",
        "Data Entry",
        "Data Science",
        "Data Visualization",
        "Facilities Management",
        "Impact Measurement",
        "Microsoft Office Suite",
        "Office Management",
        "Operations Management",
        "Project Management",
        "Tech Support",
    ],
    "Software Engineering": [
        "Android Applications",
        "GoDaddy",
        "iOS Applications",
        "Product Management",
        "Squarespace",
        "Web Backend (Java, Node, Ruby, Python, etc.)",
        "Web Development",
        "Web Frontend (JS, HTML, CSS, etc.)",
        "WordPress",
    ],
    "Writing": ["Copywriting", "Grant Writing", "Journalism", "Translation"],
}


class Command(BaseCommand):
    help = "Seeds volunteer skill categories and skills"

    def handle(self, *args, **options):
        # Clear existing data
        self.stdout.write("Clearing existing volunteer skills data...")

        # Create new categories and skills
        for category_name, skills in SKILLS_DATA.items():
            self.stdout.write(f"Creating category: {category_name}")
            category = VolunteerSkillCategory.objects.create(name=category_name)

            for skill_name in skills:
                VolunteerSkill.objects.create(name=skill_name, category=category)
                self.stdout.write(f"  - Created skill: {skill_name}")

        # Print summary
        category_count = VolunteerSkillCategory.objects.count()
        skill_count = VolunteerSkill.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created {category_count} categories and {skill_count} skills"
            )
        )
