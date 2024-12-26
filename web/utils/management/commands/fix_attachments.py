import requests
from django.core.management.base import BaseCommand
from django.conf import settings
from organization.models import Organization
from attachment.models import ActiveStorageAttachment, ActiveStorageBlob
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
  def handle(self, *args, **kwargs):
    logger.info("Fixing attachments")

    url = f"https://api.bytescale.com/v2/accounts/{settings.BYTESCALE_ACCOUNT_ID}/uploads/url"

    headers = {
      "Authorization": f"Bearer {settings.PUBLIC_BYTESCALE_API_KEY}",
      "Content-Type": "application/json"
    }

    for attachment in ActiveStorageAttachment.objects.filter(name='logo', record_type='LogoImage'):
      blob = ActiveStorageBlob.objects.get(id=attachment.blob_id)

      try:
        organization = Organization.objects.get(id=attachment.record_id)

        if organization.bytescale_id is not None:
          print(f"Organization {organization.id} already has a bytescale id {organization.bytescale_id}")
          continue
      except Organization.DoesNotExist:
        print(f"Organization with id {attachment.record_id} does not exist")
        continue
      
      s3_key = f"{blob.key}"

      if blob.content_type is None:
        continue

      file_name = f"{blob.key}.{blob.content_type.split('/')[1]}"

      payload = {
        "mime": blob.content_type,
        "metadata": {
          "s3_key": s3_key,
          "blob_id": blob.id,
          "attachment_id": attachment.id
        },
        "path": {
          "fileName": file_name,
          "folderPath": "/uploads/logos"
        },
        "url": f"https://taprootplus-files.s3.us-east-1.amazonaws.com/{s3_key}"
      }
      
      response = requests.post(url, headers=headers, json=payload)

      save_organization = False

      if response.status_code == 200:
        save_organization = True
      elif response.status_code == 403:
        # Double-check organization hasn't been updated by another process
        organization.refresh_from_db()
        if organization.bytescale_id is not None:
          print(f"Organization {organization.id} already has a bytescale id {organization.bytescale_id}")
          continue
        
        file_detail_response = requests.get(f"{url}/files/details?filePath=/uploads/logos/{file_name}", headers={
          "Authorization": f"Bearer {settings.BYTESCALE_API_KEY}",
        })
        
        if file_detail_response.status_code == 200:
          save_organization = True

      if save_organization:
        organization.bytescale_id = file_name
        organization.save()
        print(f"Updated organization {organization.id} with bytescale id {file_name}")
