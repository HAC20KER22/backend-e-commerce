from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from apps.user_auth.views import RegisterView, PermissionedView


urlpatterns = [
    path(
        'login/', 
        TokenObtainPairView.as_view(), 
        name="generate_token",
    ),
    path(
        'token/refresh', 
        TokenRefreshView.as_view(), 
        name="refresh_token",
    ),
    path(
        'register/', 
        RegisterView.as_view(),
        name="register_user",
    ),
    path(
        'protected/',
        PermissionedView.as_view(),
        name="permissioned_view",
    )
]
