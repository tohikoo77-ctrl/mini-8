from django.urls import path
from main.views.register_view import RegisterAPI,index,VerifyOTPAPI

urlpatterns = [
    path('', index, name="home"),
    path("register/", RegisterAPI.as_view(), name="register"),
    path("verify-otp/", VerifyOTPAPI.as_view()),
]
