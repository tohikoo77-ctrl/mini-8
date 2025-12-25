from rest_framework import serializers
from main.models import Product

class ProductCompareSerializer(serializers.ModelSerializer):
    category = serializers.CharField(source='category.name')
    brand = serializers.CharField(source='brand.name')

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'price',
            'category',
            'brand',
            'in_stock'
        ]