from django.urls import path

from . import views

app_name = "favorites"

urlpatterns = [
    path("favorite", views.favorite, name="favorite"),
]
