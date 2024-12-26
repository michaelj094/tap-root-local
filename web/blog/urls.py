from django.urls import path
from django.views.generic import RedirectView
from . import views

app_name = "blog"

urlpatterns = [
    path("/<slug:slug>/", views.show, name="show"),
    path("/<slug:slug>", RedirectView.as_view(url="/blog/%(slug)s/", permanent=True)),
    path("", views.index, name="index"),
]
