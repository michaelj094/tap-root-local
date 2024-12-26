from django.db import models


class OffPlatformEvent(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(blank=True, null=True)
    program_type = models.CharField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    vol_value = models.DecimalField(
        max_digits=6, decimal_places=2, blank=True, null=True
    ) # TODO check max
    npo_value = models.DecimalField(
        max_digits=6, decimal_places=2, blank=True, null=True
    ) # TODO check max
    end_date = models.DateTimeField(blank=True, null=True)
    start_date = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    npo_hours = models.IntegerField(blank=True, null=True)
    vol_hours = models.IntegerField(blank=True, null=True)
    project_category_ids = models.TextField(
        blank=True, null=True
    )  # This field type is a guess.

    class Meta:
        managed = True
        db_table = "off_platform_events"
