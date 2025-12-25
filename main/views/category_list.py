from rest_framework import generics
from main.models import Category
from main.serializers.category_list import CategoryListSerializer

class CategoryListAPIView(generics.ListAPIView):
    """
    Category list API
    - URL: /categories/
    """
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategoryListSerializer
