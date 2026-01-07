from rest_framework import serializers
from main.models import Product, ProductImage


class ProductImageSerializer(serializers.ModelSerializer):
    """Product image serializer"""
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'is_main']


class ProductListSerializer(serializers.ModelSerializer):
    """Product list serializer"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    brand_name = serializers.CharField(source='brand.name', read_only=True, allow_null=True)
    unit_name = serializers.CharField(source='unit.short_name', read_only=True, allow_null=True)
    images = ProductImageSerializer(many=True, read_only=True)
    main_image = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'price', 'in_stock', 'quantity',
            'short_description', 'created_at',
            'category', 'category_name',
            'brand', 'brand_name',
            'unit', 'unit_name',
            'images', 'main_image'
        ]
    
    def get_main_image(self, obj):
        """Asosiy rasmni qaytaradi"""
        main_image = obj.images.filter(is_main=True).first()
        if main_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(main_image.image.url)
            return main_image.image.url
        # Agar asosiy rasm bo'lmasa, birinchi rasmini qaytaradi
        first_image = obj.images.first()
        if first_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(first_image.image.url)
            return first_image.image.url
        return None
