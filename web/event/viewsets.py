from rest_framework import viewsets

from .models import OffPlatformEvent
from .serializers import OffPlatformEventSerializer


class OffPlatformEventViewSet(viewsets.ModelViewSet):
    queryset = OffPlatformEvent.objects.all()
    serializer_class = OffPlatformEventSerializer
