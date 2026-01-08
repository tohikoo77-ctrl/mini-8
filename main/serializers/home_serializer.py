from rest_framework import serializers
from main.models import Product, Category, Promotion
from main.models.news_models import New
from main.serializers.product_list import ProductListSerializer
from main.serializers.category_list import CategoryListSerializer
from main.serializers.promotion_serializer import PromotionSerializer
from main.serializers.news_serializer import NewsSerializer


class HomePageSerializer(serializers.Serializer):
    """Home page uchun serializer"""
    
    # Yangi yangiliklar (latest news)
    latest_news = NewsSerializer(many=True, read_only=True)
    
    # Yangi mahsulotlar (new products)
    new_products = ProductListSerializer(many=True, read_only=True)
    
    # Faol aksiyalar (active promotions)
    active_promotions = PromotionSerializer(many=True, read_only=True)
    
    # Kategoriyalar (categories)
    categories = CategoryListSerializer(many=True, read_only=True)
    
    # Statistikalar
    total_products = serializers.IntegerField(read_only=True)
    total_categories = serializers.IntegerField(read_only=True)
    total_news = serializers.IntegerField(read_only=True)
