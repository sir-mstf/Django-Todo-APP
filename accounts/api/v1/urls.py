from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)
from . import views

app_name = 'api-v1'

urlpatterns = [
    path('jwt/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('jwt/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('jwt/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('register/', views.CreateUserApiView.as_view(), name='register'),
    path('profile/', views.ProfileApiView.as_view(), name='profile'),
    path('forgot-password/', views.EmailForgotPasswordApiView.as_view(), name='forget-password-api'),
    path('reset-password/<str:token>', views.ResetPasswordApiView.as_view(), name='reset-password-api'),
]
