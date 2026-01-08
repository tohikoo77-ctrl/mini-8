from rest_framework import serializers
from main.models import Category


class CategoryListSerializer(serializers.ModelSerializer):
    """Category list serializer"""
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'image', 'image_url', 'created_at']
    
    def get_image_url(self, obj):
        """Image URL'ni to'liq qaytaradi"""
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None
