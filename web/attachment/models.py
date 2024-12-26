from django.db import models
from organization.models import Organization
from django.conf import settings

# Create your models here.
class ActiveStorageAttachment(models.Model):
  id = models.BigAutoField(primary_key=True)
  name = models.CharField()
  record_type = models.CharField()
  record_id = models.BigIntegerField()
  blob = models.ForeignKey('ActiveStorageBlob', models.DO_NOTHING)
  created_at = models.DateTimeField()

  class Meta:
    managed = True
    db_table = 'active_storage_attachments'
    unique_together = (('record_type', 'record_id', 'name', 'blob'),)


class ActiveStorageBlob(models.Model):
  id = models.BigAutoField(primary_key=True)
  key = models.CharField(unique=True)
  filename = models.CharField()
  content_type = models.CharField(blank=True, null=True)
  metadata = models.TextField(blank=True, null=True)
  byte_size = models.BigIntegerField()
  checksum = models.CharField()
  created_at = models.DateTimeField()

  class Meta:
    managed = True
    db_table = 'active_storage_blobs'


class LogoImage(models.Model):
  id = models.BigAutoField(primary_key=True)
  organization = models.OneToOneField(Organization, models.DO_NOTHING, blank=True, null=True)
  logo_id = models.CharField(blank=True, null=True)
  logo_filename = models.CharField(blank=True, null=True)
  logo_size = models.CharField(blank=True, null=True)
  logo_content_type = models.CharField(blank=True, null=True)
  created_at = models.DateTimeField()
  updated_at = models.DateTimeField()

  class Meta:
    managed = True
    db_table = 'logo_images'


class ProfileImage(models.Model):
  id = models.BigAutoField(primary_key=True)
  user = models.OneToOneField(settings.AUTH_USER_MODEL, models.DO_NOTHING, blank=True, null=True) # TODO: these keys will be wrong
  avatar_id = models.CharField(blank=True, null=True)
  avatar_filename = models.CharField(blank=True, null=True)
  avatar_size = models.CharField(blank=True, null=True)
  avatar_content_type = models.CharField(blank=True, null=True)
  created_at = models.DateTimeField()
  updated_at = models.DateTimeField()

  class Meta:
    managed = True
    db_table = 'profile_images'
