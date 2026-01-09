from django.urls import path
from main.views.product_sravneniya import ProductCompareAPIView

urlpatterns = [
    path('products/compare/', ProductCompareAPIView.as_view(), name='product-compare'),
]
