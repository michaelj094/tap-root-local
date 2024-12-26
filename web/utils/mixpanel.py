from mixpanel import Mixpanel
from django.conf import settings
from typing import Dict, Any, Optional
from user_profile.models import UserRole
from utils.track import identify_user_task, track_event_task


mp = Mixpanel(settings.MIXPANEL_TOKEN)

def identify_user(user, properties: Optional[Dict[str, Any]] = None) -> None:
    """Create or update a user profile in Mixpanel
    
    Args:
        user: Django User object
        properties: Optional additional properties to track
    """
    if properties is None:
        properties = {}
    
    base_properties = {
        'user_id': str(user.id),
        'date_joined': user.user_profile.created.isoformat(),
        'is_staff': user.is_staff,
        'user_role': user.user_profile.user_role if hasattr(user, 'user_profile') else None,
    }
    
    properties.update(base_properties)
    
    # Create/update the user profile in Mixpanel
    identify_user_task.delay(user.id, properties)

def track_volunteer_signup(user, properties: Optional[Dict[str, Any]] = None) -> None:
    """Track when a new volunteer signs up"""
    if properties is None:
        properties = {}
    identify_user(user, properties)
    mp.track(str(user.id), 'Volunteer Signup', properties)

def track_nonprofit_signup(user, properties: Optional[Dict[str, Any]] = None) -> None:
    """Track when a new nonprofit organization signs up"""
    if properties is None:
        properties = {}
    identify_user(user, properties)
    mp.track(str(user.id), 'Nonprofit Signup', properties)

def track_project_request(user, project_id: str, properties: Optional[Dict[str, Any]] = None) -> None:
    """Track when a nonprofit creates a new project request"""
    if properties is None:
        properties = {}
    properties.update({
        'project_id': project_id
    })
    mp.track(str(user.id), 'Project Request Created', properties)

def track_session_request(user, session_id: str, properties: Optional[Dict[str, Any]] = None) -> None:
    """Track when a nonprofit creates a new session request"""
    if properties is None:
        properties = {}
    properties.update({
        'session_id': session_id
    })
    mp.track(str(user.id), 'Session Request Created', properties)

def track_volunteer_application(user, project_id: str, properties: Optional[Dict[str, Any]] = None) -> None:
    """Track when a volunteer applies to a project"""
    if properties is None:
        properties = {}
    properties.update({
        'project_id': project_id
    })
    mp.track(str(user.id), 'Project Application Submitted', properties)

def track_project_match(user, org_id: str, project_id: str) -> None:
    """Track when a volunteer is matched with a project"""
    properties = {
        'project_id': project_id,
        'org_id': org_id
    }
    mp.track(str(user.id), 'Project Match Made', properties)

def track_session_completed(user, session_id: str, org_id: str) -> None:
    """Track when a session is completed"""
    properties = {
        'session_id': session_id,
        'org_id': org_id
    }
    mp.track(str(user.id), 'Session Completed', properties)

def track_page_view(user, page_name: str, properties: Optional[Dict[str, Any]] = None) -> None:
    """Track when a user views a page
    
    Args:
        user: Django User object
        page_name: Name/path of the page being viewed
        properties: Optional additional properties to track
    """
    if not user:
        return

    if properties is None:
        properties = {}
    
    properties.update({
        'page_name': page_name,
        'user_role': UserRole(user.user_profile.user_role).name if user.user_profile.user_role else None,
    })
    
    track_event_task.delay(str(user.id), 'Page Viewed', properties)
