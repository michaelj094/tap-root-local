from django.urls import include, path

from . import views, new_saml_views

app_name = "registration"

urlpatterns = [
    path("auth", views.welcome, name="welcome"),
    path("signup", views.role_selection, name="signup"),
    path("signup/<str:role>", views.signup, name="signup_with_role"),
    path('accounts/', include('allauth.urls')),
    path('verify', views.verify, name='verify'),
    path('verify/<str:uidb64>/<str:token>', views.verify, name='verify'),
    path('auto-verify', views.auto_verify, name='auto_verify'),
    path('resend_verification', views.resend_verification, name='resend_verification'),

    # Begin SAML
    path('saml/metadata', new_saml_views.saml_metadata, name='saml_metadata'),
    path('saml/login', new_saml_views.saml_login, name='saml_login'),
    path('saml/acs', new_saml_views.saml_acs, name='saml_acs'),
    path('saml', new_saml_views.saml_acs, name='saml_acs'),
]
