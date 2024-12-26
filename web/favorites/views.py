from django.contrib.auth.decorators import login_required
from django.contrib.contenttypes.models import ContentType
from django.http import HttpResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from project.models import Project
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from session.models import Session
from django.shortcuts import render

from .models import Favorite
from .serializers import FavoriteSerializer


class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer

    @action(detail=False, methods=["post"])
    def new(self, request):
        user = request.user
        object_id = request.data["object_id"]

        try:
            content_type = ContentType.objects.get(model=request.data["content_type"])
        except ContentType.DoesNotExist:
            return Response(
                {"detail": "Invalid content type"}, status=status.HTTP_400_BAD_REQUEST
            )

        favorite, created = Favorite.objects.get_or_create(
            user=user, content_type=content_type, object_id=object_id
        )

        if not created:
            return Response(
                {"detail": "Favorite exists"}, status=status.HTTP_400_BAD_REQUEST
            )

        return Response(FavoriteSerializer(favorite).data, status=status.HTTP_200_OK)


@login_required
def favorite(request):
    favorited = False
    type = request.POST.get('type')
    id = request.POST.get('id')

    if type == "project":
        content_type = ContentType.objects.get_for_model(Project)
    else:
        content_type = ContentType.objects.get_for_model(Session)

    if Favorite.objects.filter(user=request.user, content_type=content_type, object_id=id).exists():
        Favorite.objects.filter(user=request.user, content_type=content_type, object_id=id).delete()
    else:
        favorite = Favorite()
        favorite.content_type = content_type
        favorite.object_id = id
        favorite.user = request.user

        favorite.save()

        favorited = True

    context = {
        "id": id,
        "type": type,
        "favorited": favorited,
    }

    return render(request, "favorites/partials/favorite.html", context)
