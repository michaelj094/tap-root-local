from django.urls import path
from . import views

app_name = "project"

urlpatterns = [
    path("/<int:id>", views.show, name="show"),  # change to slug
]
