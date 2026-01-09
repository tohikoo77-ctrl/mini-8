from django.urls import path
from main.views.register_view import RegisterAPI, VerifyOTPAPI  # fayl nomiga qarab o'zgartiring

urlpatterns = [
    path('register/', RegisterAPI.as_view(), name='register'),
    path('verify-otp/', VerifyOTPAPI.as_view(), name='verify-otp'),
]
