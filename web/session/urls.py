from django.urls import path

from . import views

app_name = "session"

urlpatterns = [
    path("/<int:id>", views.show, name="show"),
    path("/start/<int:id>", views.session_inquiry_start, name="session_inquiry_start"),
]
