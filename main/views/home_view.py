from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.utils import timezone
from django.db.models import Q

from main.models import Product, Category, Promotion
from main.models.news_models import New
from main.serializers.product_list import ProductListSerializer
from main.serializers.category_list import CategoryListSerializer
from main.serializers.promotion_serializer import PromotionSerializer
from main.serializers.news_serializer import NewsSerializer


class HomePageAPIView(APIView):
    """
    Home page API
    GET /home/
    
    Qaytaradi:
    - latest_news: Oxirgi 5 ta yangilik
    - new_products: Yangi 8 ta mahsulot
    - active_promotions: Faol aksiyalar
    - categories: Barcha kategoriyalar
    - total_products: Umumiy mahsulotlar soni
    - total_categories: Umumiy kategoriyalar soni
    - total_news: Umumiy yangiliklar soni
    """
    permission_classes = [AllowAny]

    def get(self, request):
        # Yangi yangiliklar (oxirgi 5 ta)
        latest_news = New.objects.all().order_by('-created_at')[:5]
        
        # Yangi mahsulotlar (oxirgi 8 ta)
        new_products = Product.objects.filter(
            in_stock=True
        ).select_related('category', 'brand', 'unit').prefetch_related('images')[:8]
        
        # Faol aksiyalar
        now = timezone.now()
        active_promotions = Promotion.objects.filter(
            is_active=True,
            start_date__lte=now
        ).filter(
            Q(end_date__isnull=True) | Q(end_date__gte=now)
        )[:5]
        
        # Barcha kategoriyalar
        categories = Category.objects.all().order_by('name')
        
        # Statistikalar
        total_products = Product.objects.count()
        total_categories = Category.objects.count()
        total_news = New.objects.count()
        
        # Serializerlar (request context bilan)
        news_serializer = NewsSerializer(latest_news, many=True, context={'request': request})
        products_serializer = ProductListSerializer(new_products, many=True, context={'request': request})
        promotions_serializer = PromotionSerializer(active_promotions, many=True, context={'request': request})
        categories_serializer = CategoryListSerializer(categories, many=True, context={'request': request})
        
        # Response
        response_data = {
            'success': True,
            'data': {
                'latest_news': news_serializer.data,
                'new_products': products_serializer.data,
                'active_promotions': promotions_serializer.data,
                'categories': categories_serializer.data,
                'statistics': {
                    'total_products': total_products,
                    'total_categories': total_categories,
                    'total_news': total_news,
                }
            }
        }
        
        return Response(response_data, status=status.HTTP_200_OK)
