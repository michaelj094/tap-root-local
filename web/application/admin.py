from django.contrib import admin
from django.utils.html import format_html
from .models import AdminReport


# Register your models here.
class AdminReportAdmin(admin.ModelAdmin):
    list_display = ("name", "report_type", "created_at", "download_link")
    
    def download_link(self, obj):
        if obj.file:
            return format_html('<a href="{}" target="_blank">Download</a>', obj.file.url)
        return "No file available"
    download_link.short_description = "Download"


admin.site.register(AdminReport, AdminReportAdmin)
