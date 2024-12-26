from django.core.management.base import BaseCommand
from attachment.models import LogoImage, ProfileImage
from django.conf import settings
from organization.models import Organization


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

    for organization in Organization.objects.filter(bytescale_id__isnull=True, state="approved"):
      print(f"Processing organization {organization.id}")

      logo = LogoImage.objects.filter(organization_id=organization.id).first()

      if logo is None or logo.logo_id is None or logo.logo_content_type is None:
        continue

      print(f"Processing logo {logo.id} for organization {logo.organization_id}")

      if organization.bytescale_id is not None:
        print(f"Organization {organization.id} already has a bytescale id {organization.bytescale_id}")
        continue

      file_name = f"{logo.id}-{logo.logo_id}.{logo.logo_content_type.split('/')[1]}"
      
      # Check if file exists in Bytescale first
      file_detail_response = requests.get(
        f"{url}/files/details?filePath=/uploads/logos/{file_name}",
        headers={"Authorization": f"Bearer {settings.BYTESCALE_API_KEY}"}
      )

      print(f"File detail response: {file_detail_response.status_code}")
      
      if file_detail_response.status_code == 200:
        bytescale_id = f"/uploads/logos/{file_name}"
        organization.bytescale_id = bytescale_id
        organization.save()
      else:
        print(f"File does not exist in Bytescale for logo {logo.id}")
        # s3_key = f"images/production/logo-image/{logo.logo_id}"
        # file_name = f"{logo.id}-{logo.logo_id}.{logo.logo_content_type.split('/')[1]}"

        # payload = {
        #   "mime": logo.logo_content_type,
        #   "metadata": {
        #     "s3_key": s3_key,
        #     "id": logo.id,
        #     "logo_id": logo.logo_id
        #   },
        #   "path": {
        #     "fileName": file_name,
        #     "folderPath": "/uploads/logos"
        #   },
        #   "url": f"https://taprootplus-files.s3.us-east-1.amazonaws.com/{s3_key}"
        # }

        # response = requests.post(full_url, headers=headers, json=payload)

        # print(f"S3 Response: {response.status_code}")

        # bytescale_id = None
        # if response.status_code == 200:
        #   bytescale_id = f"/uploads/logos/{file_name}"
        #   organization.bytescale_id = bytescale_id
        #   organization.save()
        # elif response.status_code == 403:
        #   full_endpoint = f"{url}/files/details?filePath=/uploads/logos/{file_name}"

        #   file_detail_response = requests.get(full_endpoint, headers={
        #     "Authorization": f"Bearer {settings.BYTESCALE_API_KEY}",
        #   })
          
        #   if file_detail_response.status_code == 200:
        #     bytescale_id = file_name

        # if bytescale_id is not None:
        #   try:
        #     organization = Organization.objects.get(id=logo.organization_id)

        #     if organization.bytescale_id is None or organization.bytescale_id != file_name:
        #       organization.bytescale_id = bytescale_id
        #       organization.save()
        #       print(f"Updated organization {organization.id} with bytescale id {bytescale_id}")
        #   except Organization.DoesNotExist:
        #     print(f"Organization with id {logo.organization_id} does not exist")

