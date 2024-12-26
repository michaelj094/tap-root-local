from django.urls import path

from . import views

app_name = "event"

urlpatterns = [
    path("/<slug:slug>/", views.show, name="show"),
    path("/<slug:slug>", views.show),
    path("", views.index, name="index"),
]
