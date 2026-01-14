from django.urls import path
from main.views.login_out import (
    SendOTPView,
    LoginView,
    LogoutView,
    PasswordResetRequestView,
    PasswordResetConfirmView,
)

urlpatterns = [
    # OTP yuborish
    path('auth/send-otp/', SendOTPView.as_view(), name='send-otp'),

    # OTP orqali login
    path('auth/login/', LoginView.as_view(), name='login'),

    # Logout (token o‘chirish)
    path('auth/logout/', LogoutView.as_view(), name='logout'),

    # Parol tiklash uchun OTP yuborish
    path('auth/password-reset-request/', PasswordResetRequestView.as_view(), name='password-reset-request'),

    # Parolni yangilash (OTP orqali)
    path('auth/password-reset-confirm/', PasswordResetConfirmView.as_view(), name='password-reset-confirm'),
]
