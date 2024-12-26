from django.core.management.base import BaseCommand
from attachment.models import LogoImage, ProfileImage
from django.conf import settings
from organization.models import Organization, PartnerOrganization
from attachment.models import ActiveStorageAttachment, ActiveStorageBlob


class Command(BaseCommand):
  help = 'Transfer images from S3 to Bytescale'

  def handle(self, *args, **kwargs):
    import requests

    url = f"https://api.bytescale.com/v2/accounts/{settings.BYTESCALE_ACCOUNT_ID}"
    endpoint = "/uploads/url"
    full_url = f"{url}{endpoint}"

    headers = {
      "Authorization": f"Bearer {settings.PUBLIC_BYTESCALE_API_KEY}",
      "Content-Type": "application/json"
    }

    partner_organizations = PartnerOrganization.objects.all()

    for partner_organization in partner_organizations:
      print(f"Processing partner organization {partner_organization.id}")

      active_storage_attachments = ActiveStorageAttachment.objects.filter(record_type="PartnerOrganization", record_id=partner_organization.id)

      if active_storage_attachments.count() == 0:
        print(f"-- No active storage attachments found for partner organization {partner_organization.id}")
        continue

      for active_storage_attachment in active_storage_attachments:
        print(f"-- Processing active storage attachment {active_storage_attachment.id} for partner organization {partner_organization.id}")

        blob = ActiveStorageBlob.objects.filter(id=active_storage_attachment.blob_id).first()

        if blob is None:
          print(f"-- No blob found for active storage attachment {active_storage_attachment.id}")
          continue

        # Get from S3
        s3_key = f"{blob.key}"
        file_name = f"{active_storage_attachment.name}-{blob.id}.{blob.filename.split('.')[-1]}"

        print(f"-- S3 key: {s3_key}")
        print(f"-- File name: {file_name}")

        payload = {
          "mime": blob.content_type,
          "metadata": {
            "s3_key": s3_key,
            "blob_id": blob.id,
            "partner_organization_id": partner_organization.id
          },
          "path": {
            "fileName": file_name,
            "folderPath": "/uploads/partners"
          },
          "url": f"https://taprootplus-files.s3.us-east-1.amazonaws.com/{s3_key}"
        }

        # Upload to Bytescale
        response = requests.post(full_url, headers=headers, json=payload)

        # Set bytescale_id
        if response.status_code == 200:
          print(f"-- Successfully uploaded to Bytescale")
        else:
          print(f"-- Error uploading to Bytescale: {response.status_code} {response.text}")
