from django.urls import path

from . import views

app_name = "opportunity"

urlpatterns = [
    path("", views.index, name="index")
]
