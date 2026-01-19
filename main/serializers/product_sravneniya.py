# main/serializers/product_sravneniya.py
from rest_framework import serializers
from main.models import Product

class ProductCompareSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    brand_name = serializers.CharField(source='brand.name', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'category_name', 'brand_name',
            'unit', 'price', 'in_stock', 'quantity', 'created_at'
        ]
