from django.urls import path
from main.views.product_detail import ProductDetailAPIView

urlpatterns = [
    path('products/detail/<int:pk>/', ProductDetailAPIView.as_view(), name='product-detail'),
]
