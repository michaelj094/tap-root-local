from django.db import models
import os
import uuid
from django.utils import timezone


class ReportType(models.TextChoices):
    PROJECT = "project", "Project Report"
    SESSION = "session", "Session Report"
    USER = "user", "User Report"
    PROJECT_INQUIRY = "project_inquiry", "Project Inquiry Report"
    SESSION_INQUIRY = "session_inquiry", "Session Inquiry Report"


def report_upload_path(instance, filename):
    # Store files under a "reports/" directory, and give them a unique name
    ext = os.path.splitext(filename)[1]
    return f"reports/{uuid.uuid4()}{ext}"


class AdminReport(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to=report_upload_path, blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    report_type = models.CharField(
        max_length=20, choices=ReportType.choices, default=ReportType.PROJECT
    )

    def __str__(self):
        return f"{self.name} ({self.get_report_type_display()})"
