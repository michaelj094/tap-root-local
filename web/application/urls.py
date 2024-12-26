from django.urls import path

from . import views

app_name = "application"

urlpatterns = [
    path("/new/<str:type>/<int:id>", views.apply_or_edit, name="apply"),
    path("/edit/<str:type>/<int:id>", views.apply_or_edit, name="edit"),
    path("/success", views.success, name="success"),
    path("/withdraw/<str:type>/<int:id>", views.withdraw, name="withdraw"),
    path("/start/<str:type>/<int:id>", views.start, name="start"),
]
