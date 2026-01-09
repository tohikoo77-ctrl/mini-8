from django.urls import path, include
from rest_framework.routers import DefaultRouter
from main.views.likedproduct_crud_view import LikedProductViewSetAPI

router = DefaultRouter()
router.register(r'liked-products', LikedProductViewSetAPI, basename='liked-product')

urlpatterns = [
    path('', include(router.urls)),
]
