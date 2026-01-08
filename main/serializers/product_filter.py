import django_filters
from main.models import Product

class ProductFilter(django_filters.FilterSet):
    # Price range filter
    price_min = django_filters.NumberFilter(field_name="price", lookup_expr='gte')
    price_max = django_filters.NumberFilter(field_name="price", lookup_expr='lte')

    # Oddiy filterlar
    category = django_filters.CharFilter(field_name='category__slug', lookup_expr='iexact')
    brand = django_filters.CharFilter(field_name='brand__slug', lookup_expr='iexact')
    in_stock = django_filters.BooleanFilter(field_name='in_stock')

    class Meta:
        model = Product
        fields = ['category', 'brand', 'in_stock', 'price_min', 'price_max']
