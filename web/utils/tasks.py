from celery import shared_task
from django.core.management import call_command
from application.models import AdminReport
from project.models import Project
from organization.models import Organization
from django.core.files.base import File
import tempfile
import csv
from datetime import datetime
from user_profile.models import UserProfile
from project.models import ProjectInquiry
from session.models import SessionInquiry
from django.db import connection

def execute_raw_sql(sql_query, params=None):
    """
    Execute a raw SQL query using Django's database connection.
    
    Args:
        sql_query (str): The SQL query to execute
        params (list|tuple): Query parameters to prevent SQL injection
        
    Returns:
        list: List of dictionaries containing the query results
    """
    with connection.cursor() as cursor:
        cursor.execute(sql_query, params or ())
        if cursor.description is None:
            return []
            
        columns = [col[0] for col in cursor.description]
        return [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]

@shared_task(name="utils.tasks.index_results")
def index_results():
    """
    Celery task to index results from the database.
    """
    try:
        call_command("index_results")
        return "Successfully indexed results"
    except Exception as e:
        # Let Celery handle the retry
        raise


@shared_task(name="utils.tasks.clean_sessions")
def clean_sessions():
    """
    Celery task to clean expired sessions from the database.
    """
    try:
        call_command("clearsessions")
        return "Successfully cleaned expired sessions"
    except Exception as e:
        # Let Celery handle the retry
        raise


def get_queryset_for_report_type(report_type, filter_kwargs):
    if report_type == "project":
        return Project.objects.filter(**filter_kwargs)
    elif report_type == "session":
        from session.models import Session
        return Session.objects.filter(**filter_kwargs)
    elif report_type == "project_inquiry":
        from project.models import ProjectInquiry
        return ProjectInquiry.objects.filter(**filter_kwargs)
    elif report_type == "session_inquiry":
        from session.models import SessionInquiry
        return SessionInquiry.objects.filter(**filter_kwargs)
    elif report_type == "organization":
        return Organization.objects.filter(**filter_kwargs)
    else:
        raise ValueError("Unknown report type")


def create_csv_data_for_report_type(report_type, queryset):
    csv_rows = []
    if report_type == "session_inquiry":
        # Define headers
        headers = [
            "Session Inquiry ID",
            "Session Inquiry State",
            "User ID",
            "User Email",
            "User First Name",
            "User Last Name",
            "Organization Name",
            "Organization ID",
            "Organization Contact Email",
            "Session ID",
            "Session Category",
            "Created At",
            "Completed At"
        ]
        csv_rows.append(headers)
        
        # Prefetch related data to avoid N+1 queries
        queryset = queryset.select_related(
            'user__user_profile',
            'session__organization',
            'session__project_category'
        )
        
        for obj in queryset:
            user_profile = obj.user.user_profile if obj.user else None
            organization = obj.session.organization if obj.session else None
            org_contact = organization.user.user_profile if organization and organization.user else None
            
            sql = """
                SELECT created_at 
                FROM versions 
                WHERE item_id = %s
                AND item_type = 'SessionInquiry'
                AND event = ANY(%s)
                LIMIT 1
            """
            results = execute_raw_sql(sql, [obj.id, ['complete']])
            completed_at = results[0]['created_at'] if results else ""
            
            row = [
                obj.id,
                obj.get_state_display(),
                obj.user.id if obj.user else "",
                user_profile.email if user_profile else "",
                user_profile.first_name if user_profile else "",
                user_profile.last_name if user_profile else "",
                organization.name if organization else "",
                organization.id if organization else "",
                org_contact.email if org_contact else "",
                obj.session.id if obj.session else "",
                obj.session.project_category.name if obj.session and obj.session.project_category else "",
                obj.created_at,
                completed_at
            ]
            csv_rows.append(row)
    elif report_type == "project_inquiry":
        # Define headers
        headers = [
            "Project Inquiry ID",
            "Project Inquiry State",
            "User ID",
            "User Email",
            "User First Name",
            "User Last Name",
            "Organization Name",
            "Organization ID",
            "Organization Contact Email",
            "Project ID",
            "Project Category",
            "Created At",
            "Completed At"
        ]
        csv_rows.append(headers)
        
        # Prefetch related data to avoid N+1 queries
        queryset = queryset.select_related(
            'user__user_profile',
            'project__organization',
            'project__project_category'
        )
        
        for obj in queryset:
            user_profile = obj.user.user_profile if obj.user else None
            organization = obj.project.organization if obj.project else None
            org_contact = organization.user.user_profile if organization and organization.user else None
            
            sql = """
                SELECT created_at 
                FROM versions 
                WHERE item_id = %s
                AND item_type = 'ProjectInquiry'
                AND event = ANY(%s)
                LIMIT 1
            """
            results = execute_raw_sql(sql, [obj.id, ['pbc_complete', 'npo_complete', 'admin_complete']])
            completed_at = results[0]['created_at'] if results else ""
            
            row = [
                obj.id,
                obj.get_state_display(),
                obj.user.id if obj.user else "",
                user_profile.email if user_profile else "",
                user_profile.first_name if user_profile else "",
                user_profile.last_name if user_profile else "",
                organization.name if organization else "",
                organization.id if organization else "",
                org_contact.email if org_contact else "",
                obj.project.id if obj.project else "",
                obj.project.project_category.name if obj.project and obj.project.project_category else "",
                obj.created_at,
                completed_at
            ]
            csv_rows.append(row)
    elif report_type == "project":
        # Define headers
        print("project+>>>>>>>>>>>>>>>>>>>>>>>>")
        headers = [
            "Project ID",
            "Project Category",
            "Project Description",
            "User ID",
            "User Email",
            "User First Name", 
            "User Last Name",
            "Organization Name",
            "Organization ID",
            "Project State",
            "Number of Applications",
            "Created At",
            "Completed At"
        ]
        csv_rows.append(headers)
        
        # Prefetch related data to avoid N+1 queries
        queryset = queryset.select_related(
            'project_category',
            'user__user_profile',
            'organization'
        )
        
        for obj in queryset:
            user_profile = UserProfile.objects.filter(id=obj.user_id).first()
            project_inquiries_count = ProjectInquiry.objects.filter(project_id=obj.id).count()
            
            sql = """
                SELECT created_at 
                FROM versions 
                WHERE item_id = %s
                AND item_type = 'Project'
                AND event = ANY(%s)
                LIMIT 1
            """
            results = execute_raw_sql(sql, [obj.id, ['pbc_complete', 'npo_complete', 'admin_complete']])
            completed_at = results[0]['created_at'] if results else ""
            
            row = [
                obj.id,
                obj.project_category.name if obj.project_category else "",
                obj.description or "",
                obj.user.id if obj.user else "",
                user_profile.email if user_profile else "",
                user_profile.first_name if user_profile else "",
                user_profile.last_name if user_profile else "",
                obj.organization.name if obj.organization else "",
                obj.organization.id if obj.organization else "",
                obj.get_state_display(),
                project_inquiries_count,
                obj.created_at,
                completed_at
            ]
            csv_rows.append(row)
    elif report_type == "session":
        # Define headers
        headers = [
            "Session ID",
            "Session Category",
            "Session Description",
            "User ID",
            "User Email",
            "User First Name", 
            "User Last Name",
            "Organization Name",
            "Organization ID",
            "Session State",
            "Number of Applications",
            "Created At",
            "Completed At"
        ]
        csv_rows.append(headers)
        
        # Prefetch related data to avoid N+1 queries
        queryset = queryset.select_related(
            'project_category',
            'user__user_profile',
            'organization'
        )
        
        for obj in queryset:
            user_profile = obj.user.user_profile if obj.user else None
            session_inquiries_count = SessionInquiry.objects.filter(session_id=obj.id).count()
            
            sql = """
                SELECT created_at 
                FROM versions 
                WHERE item_id = %s
                AND item_type = 'Session'
                AND event = ANY(%s)
                LIMIT 1
            """
            results = execute_raw_sql(sql, [obj.id, ['complete']])
            completed_at = results[0]['created_at'] if results else ""
            
            row = [
                obj.id,
                obj.project_category.name if obj.project_category else "",
                obj.description or "",
                obj.user.id if obj.user else "",
                user_profile.email if user_profile else "",
                user_profile.first_name if user_profile else "",
                user_profile.last_name if user_profile else "",
                obj.organization.name if obj.organization else "",
                obj.organization.id if obj.organization else "",
                obj.get_state_display(),
                session_inquiries_count,
                obj.created_at,
                completed_at
            ]
            csv_rows.append(row)
    elif report_type=="organization":
        print("@@@@@@@@@@@@@@@@@@@@@@@@@@")
         # Define headers
        headers = [
            "Organization ID",
            "Organization Name",
            "Created date",
            "Identification Authority (US,Uk,EU,India,Or Canada)",
            "Organization Location State",
            "Organization Location City", 
            "Identification number",
            "Organization state (applied,approved, or rejected)",
            "Organization owner ID(i,e which user account is the owner of the Org profile?)",
            "Organization owner email address",
            "Organization owner first name (user.user_profile)",
            "Organization owner last name",
            "Issue area",
            "Program focus areas",
            "Annual budget",
            "Leadership type",
            "Community served",
            "Projects completed #",
            "Sessions completed #",
        ]
        csv_rows.append(headers)
        
        # Prefetch related data to avoid N+1 queries
        queryset = queryset.select_related(
            'organizations',
            'users',
        )
        
        for obj in queryset:
            print("111111111111111111",obj);
            # user_profile = UserProfile.objects.filter(id=obj.user_id).first()
            
            # sql = """
            #     SELECT created_at 
            #     FROM versions 
            #     WHERE item_id = %s
            #     AND item_type = 'Project'
            #     AND event = ANY(%s)
            #     LIMIT 1
            # """
            # results = execute_raw_sql(sql, [obj.id, ['pbc_complete', 'npo_complete', 'admin_complete']])
            # completed_at = results[0]['created_at'] if results else ""
            
            # row = [
            #     obj.id,
            #     obj.project_category.name if obj.project_category else "",
            #     obj.description or "",
            #     obj.user.id if obj.user else "",
            #     user_profile.email if user_profile else "",
            #     user_profile.first_name if user_profile else "",
            #     user_profile.last_name if user_profile else "",
            #     obj.organization.name if obj.organization else "",
            #     obj.organization.id if obj.organization else "",
            #     obj.get_state_display(),
            #     project_inquiries_count,
            #     obj.created_at,
            #     completed_at
            # ]
            # csv_rows.append(row)
    else:
        raise ValueError("Unknown report type")

    return csv_rows


@shared_task(name="utils.tasks.generate_csv_report")
def generate_csv_report(filter_kwargs, report_name, report_type):
    # Get the appropriate queryset

    queryset = get_queryset_for_report_type(report_type, filter_kwargs)
    report_name = (
        f"{report_name}_{report_type}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}"
    )
    print("report_name111"+report_name)

    # Generate CSV content
    with tempfile.NamedTemporaryFile(
        mode="w+", delete=False, newline="", suffix=".csv"
    ) as tmp:
        writer = csv.writer(tmp)
        csv_rows = create_csv_data_for_report_type(report_type, queryset)
        for row in csv_rows:
            writer.writerow(row)
        tmp.flush()
        tmp_name = tmp.name

    # Create an AdminReport instance and attach the file
    admin_report = AdminReport.objects.create(name=report_name, report_type=report_type)

    with open(tmp_name, "rb") as f:
        admin_report.file.save(f"{report_name}.csv", File(f), save=True)

    # Cleanup temp file if desired
    return admin_report.id
