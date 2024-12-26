from rest_framework import serializers

from . import models


class ProjectSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = models.Project
        fields = ["description", "user_id", "satisfaction_rating", "publish_externally", "enable_success_story", "is_visible"]


class ProjectInquirySerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = models.ProjectInquiry
        fields = ["hours"]
