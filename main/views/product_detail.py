from rest_framework.generics import RetrieveAPIView
from main.models import Product
from main.serializers.product_detail import ProductDetailSerializer


class ProductDetailAPIView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializer
