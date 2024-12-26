from rest_framework import serializers

from . import models


class SessionSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = models.Session
        fields = ["description"]
