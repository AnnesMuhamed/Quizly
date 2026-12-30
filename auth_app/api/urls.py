from django.urls import path

from . import views
from .views import (
    CookieTokenObtainPairView,
    CookieTokenRefreshView,
    RegistrationView,
    LogoutView,
)


urlpatterns = [
    path('register/', RegistrationView.as_view(), name='registration'),
    path('login/', CookieTokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', CookieTokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('hello/', views.HelloWorldView.as_view(), name='hello')
]
