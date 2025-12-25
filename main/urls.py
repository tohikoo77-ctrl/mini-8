from django.urls import path
from main.views.aksiya import PromotionListAPIView, PromotionDetailAPIView
from main.views.news import NewsListApi, NewsDetailApi
from main.views.login_out import SendOTPView,  LoginView,  LogoutView,  PasswordResetRequestView, PasswordResetConfirmView
from main.views.adress import UserAddressListCreateAPIView,UserAddressDetailAPIView


urlpatterns = [
    # Promotions
    path("promotions/", PromotionListAPIView.as_view()),
    path("promotions/<int:id>/", PromotionDetailAPIView.as_view()),

    # News
    path("news/", NewsListApi.as_view()),
    path("news/<int:id>/", NewsDetailApi.as_view()),

    # Auth
    path("auth/send-otp/", SendOTPView.as_view()),
    path("auth/login/", LoginView.as_view()),
    path("auth/logout/", LogoutView.as_view()),

    # Password reset
    path("auth/password-reset/request/", PasswordResetRequestView.as_view()),
    path("auth/password-reset/confirm/", PasswordResetConfirmView.as_view()),

    # Addresses
    path("addresses/", UserAddressListCreateAPIView.as_view()),
    path("addresses/<int:id>/", UserAddressDetailAPIView.as_view()),

]
