from django.db import models


# Create your models here.
class Resource(models.Model):
    title = models.TextField()
    body = models.TextField(blank=True, null=True)
    website = models.TextField(blank=True, null=True)
    weight = models.IntegerField()
    image_id = models.TextField(blank=True, null=True)
    image_filename = models.TextField(blank=True, null=True)
    image_size = models.IntegerField(blank=True, null=True)
    image_content_type = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'resources'
