from rest_framework import serializers
from main.models.news_models import New, NewsType


class NewsSerializer(serializers.ModelSerializer):
    """News serializer"""
    image_url = serializers.SerializerMethodField()
    new_type_name = serializers.CharField(source='new_type.name', read_only=True)
    
    class Meta:
        model = New
        fields = [
            'id', 'title', 'description', 'short_desc', 
            'image', 'image_url', 'new_type', 'new_type_name',
            'created_at', 'updated_at'
        ]
    
    def get_image_url(self, obj):
        """Image URL'ni to'liq qaytaradi"""
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class NewsTypeSerializer(serializers.ModelSerializer):
    count = serializers.SerializerMethodField()

    class Meta:
        model = NewsType
        fields = '__all__'

    def get_count(self, obj):
        return obj.news.count()

