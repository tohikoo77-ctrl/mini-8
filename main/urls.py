from django.urls import path, include
from rest_framework.routers import DefaultRouter

from main.views.aksiya import PromotionListAPIView, PromotionDetailAPIView
from main.views.news import NewsListApi, NewsDetailApi
from main.views.login_out import SendOTPView, LoginView, LogoutView, PasswordResetRequestView, PasswordResetConfirmView
from main.views.adress import UserAddressListCreateAPIView, UserAddressDetailAPIView
from main.views.news_view import NewsAPIView, NewsTypeAPIView
from main.views.register_view import RegisterAPI, VerifyOTPAPI, index
from .views.likedproduct_crud_view import LikedProductViewSetAPI
from .views.promotion_views import PromotionList, PromotionDetail
from .views import ChangePasswordView

router = DefaultRouter()
router.register('likedproducts', LikedProductViewSetAPI)

urlpatterns = [
    # Promotions
    path("promotions/", PromotionListAPIView.as_view()),
    path("promotions/<int:id>/", PromotionDetailAPIView.as_view()),
    path('promotions/', PromotionList.as_view(), name='promotion-list'),
    path('promotions/<int:pk>/', PromotionDetail.as_view(), name='promotion-detail'),

    # News
    path("news/", NewsListApi.as_view()),
    path("news/<int:id>/", NewsDetailApi.as_view()),
    path('news/', NewsAPIView.as_view()),
    path('newstype/', NewsTypeAPIView.as_view()),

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

    # Register / OTP
    path('regis/', RegisterAPI.as_view(), name='register'),
    path('Otp/', VerifyOTPAPI.as_view(), name='Otp'),
    path("", index , name="home"),

    # Router
    path('', include(router.urls)),
]
