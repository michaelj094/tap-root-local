from rest_framework import serializers

from . import models


class OffPlatformEventSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = models.OffPlatformEvent
        fields = ["title"]
