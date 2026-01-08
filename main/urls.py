from django.urls import path, include
from rest_framework.routers import DefaultRouter

from main.views.aksiya import PromotionListAPIView, PromotionDetailAPIView
from main.views.news import NewsListApi, NewsDetailApi
from main.views.login_out import SendOTPView,LoginView,LogoutView,PasswordResetRequestView,PasswordResetConfirmView

from main.views.adress import UserAddressListCreateAPIView, UserAddressDetailAPIView
from main.views.news_view import NewsTypeAPIView
from main.views.register_view import RegisterAPI
from .views.likedproduct_crud_view import LikedProductViewSetAPI
from .views.product_list import ProductViewSet


router = DefaultRouter()
router.register('likedproducts', LikedProductViewSetAPI)
router.register('products', ProductViewSet)  # Product list & detail

urlpatterns = [
    path("", include(router.urls)),

    # Promotions
    path("promotions/", PromotionListAPIView.as_view()),
    path("promotions/<int:pk>/", PromotionDetailAPIView.as_view()),

    # News
    path("news/", NewsListApi.as_view()),
    path("news/<int:pk>/", NewsDetailApi.as_view()),
    path("newstype/", NewsTypeAPIView.as_view()),

    # Auth
    path("auth/send-otp/", SendOTPView.as_view()),
    path("auth/login/", LoginView.as_view()),
    path("auth/logout/", LogoutView.as_view()),
    path("auth/register/", RegisterAPI.as_view()),

    # Password reset
    path("auth/password-reset/request/", PasswordResetRequestView.as_view()),
    path("auth/password-reset/confirm/", PasswordResetConfirmView.as_view()),

    # Addresses
    path("addresses/", UserAddressListCreateAPIView.as_view()),
    path("addresses/<int:pk>/", UserAddressDetailAPIView.as_view()),
]

