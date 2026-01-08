
from django.urls import path
from main.views.news_view import NewsAPIView, NewsTypeAPIView
from main.views.register_view import RegisterAPI, VerifyOTPAPI,index



from django.urls import path, include
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
from .views.likedproduct_crud_view import LikedProductViewSetAPI
from .views.promotion_views import PromotionList, PromotionDetail
from main.views.news_view import NewsAPIView, NewsTypeAPIView
router.register('likedproducts', LikedProductViewSetAPI)
























from main.views.order_viwes import CreateOrderAPIView













urlpatterns = [
    path('promotions/', PromotionList.as_view(), name='promotion-list'),
    path('promotions/<int:pk>/', PromotionDetail.as_view(), name='promotion-detail'),
    path('news/', NewsAPIView.as_view()),
    path('newstype/', NewsTypeAPIView.as_view()),

    path('regis/', RegisterAPI.as_view(), name='register'),
    path('Otp/', VerifyOTPAPI.as_view(), name='Otp'),
    path('order/', CreateOrderAPIView.as_view(), name='order'),
    path("", index , name="home")

]




