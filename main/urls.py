from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views.likedproduct_crud_view import LikedProductViewSetAPI
from .views.promotion_views import PromotionList, PromotionDetail
from main.views.news_view import NewsAPIView, NewsTypeAPIView
from main.views.product_list import ProductViewSet
from main.views.category_list import CategoryListAPIView
from main.views.product_sravneniya import ProductCompareAPIView
from main.views.user_views import UserProfileUpdateAPIView  # Update view
from main.views.home_view import HomePageAPIView

router = DefaultRouter()
router.register('likedproducts', LikedProductViewSetAPI)
router.register('products', ProductViewSet)  # Product list & detail

urlpatterns = [
    # Home page
    path('home/', HomePageAPIView.as_view(), name='home-page'),
    
    # Promotions
    path('promotions/', PromotionList.as_view(), name='promotion-list'),
    path('promotions/<int:pk>/', PromotionDetail.as_view(), name='promotion-detail'),
    # News
    path('news/', NewsAPIView.as_view()),
    path('newstype/', NewsTypeAPIView.as_view()),

    # Product comparison
    path('products/compare/', ProductCompareAPIView.as_view(), name='product-compare'),

    # Category list
    path('categories/', CategoryListAPIView.as_view(), name='category-list'),

    # User profile update
    path('profile/update/', UserProfileUpdateAPIView.as_view(), name='profile-update'),


    # Router (likedproducts, products)
    path('', include(router.urls)),  # Router har doim ohirida bo'lishi kerak
]

