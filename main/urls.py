
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from main.views.news_view import NewsAPIView, NewsTypeAPIView
from main.views.register_view import RegisterAPI, VerifyOTPAPI,index



from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views.order_viwes import CreateOrderAPIView

router = DefaultRouter()
from .views.likedproduct_crud_view import LikedProductViewSetAPI
from .views.promotion_views import PromotionList, PromotionDetail
from main.views.news_view import NewsAPIView, NewsTypeAPIView
router.register('likedproducts', LikedProductViewSetAPI)














































urlpatterns = [
    path('promotions/', PromotionList.as_view(), name='promotion-list'),
    path('promotions/<int:pk>/', PromotionDetail.as_view(), name='promotion-detail'),
    path('news/', NewsAPIView.as_view()),
    path('newstype/', NewsTypeAPIView.as_view()),

    path('regis/', RegisterAPI.as_view(), name='register'),
    path('Otp/', VerifyOTPAPI.as_view(), name='Otp'),
    path("", index , name="home"),
    path("orders/create/", CreateOrderAPIView.as_view()),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

]



