from django.conf import settings
from django.contrib.contenttypes.fields import (
    GenericForeignKey,
)
from django.contrib.contenttypes.models import ContentType
from django.db import models


class Favorite(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    favoritable_type = models.CharField(blank=True, null=True) # TODO legacy, remove field
    favoritable_id = models.BigIntegerField(blank=True, null=True) # legacy, remove field
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, blank=True, null=True)
    object_id = models.BigIntegerField(blank=True, null=True)
    favoritable = GenericForeignKey('content_type', 'object_id')

    class Meta:
        managed = True
        db_table = 'favorites'
