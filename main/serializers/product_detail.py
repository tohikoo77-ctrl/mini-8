from rest_framework import serializers
from main.models import Product

class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'  # yoki list qilishingiz mumkin: ['id', 'name', 'price', 'category', 'brand', 'description']
