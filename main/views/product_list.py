from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from main.models import Product
from main.serializers.product_list import ProductListSerializer  # List serializer
from main.serializers.product_detail import ProductDetailSerializer  # Detail serializer
from main.serializers.product_filter import ProductFilter  # Filter class


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Product API:
    - List: /products/            (ProductListSerializer)
    - Detail: /products/<id>/     (ProductDetailSerializer)
    - Filter: category, brand, in_stock, price range
    - Search: name, short_description, full_description
    - Ordering: price, created_at, name
    """

    # ======================================================
    #  Queryset: barcha Productlarni olib keladi
    # ======================================================
    queryset = Product.objects.all().select_related('category', 'brand', 'unit').prefetch_related('images',
                                                                                                  'promotions')

    # ======================================================
    # Filter + Search + Ordering
    # ======================================================
    filter_backends = [
        DjangoFilterBackend,  # Filter qilish uchun
        filters.SearchFilter,  # Search qilish uchun
        filters.OrderingFilter  # Tartiblash uchun
    ]

    # Filter qilish uchun
    filterset_class = ProductFilter  # <<< product_filter.py ichidagi filter

    # Search qilish mumkin bo'lgan fieldlar
    search_fields = ['name', 'short_description', 'full_description']

    # Ordering qilish mumkin bo'lgan fieldlar
    ordering_fields = ['price', 'created_at', 'name']

    # Default ordering
    ordering = ['-created_at']

    # ======================================================
    # Serializer tanlash (List vs Detail)
    # ======================================================
    def get_serializer_class(self):
        """
        Agar detail (retrieve) bo‘lsa → ProductDetailSerializer
        Aks holda (list) → ProductListSerializer
        """
        if self.action == 'retrieve':
            return ProductDetailSerializer
        return ProductListSerializer
