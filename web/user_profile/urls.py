from django.urls import path

from . import views

app_name = "user_profile"

urlpatterns = [
    path("/setup", views.create_profile, name="create"),
    path("/strengths/category", views.strengths_category, name="strengths_category"),
    path("/strengths/select", views.select_subcategory, name="select_subcategory"),
    path("/selection/remove", views.remove_selection, name="remove_selection"),
    path("/causes/select", views.select_cause, name="select_cause"),
    path("/uploadcare", views.uploadcare, name="uploadcare"),
]
