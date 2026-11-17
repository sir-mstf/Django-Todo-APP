from django.urls import path, include
from . import views

app_name = 'accounts'

urlpatterns = [
    # path('', views.IndexView.as_view(), name='index'),
    path('', include('django.contrib.auth.urls')),
    path('sign-up/', views.SignupView.as_view(), name='sign-up'),
    path('email-activation/<activation_code>', views.ActivateAccount.as_view(), name='email-activation'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    # path('test/', views.test, name='test'),
    path('api/v1/', include('accounts.api.v1.urls')),
]
