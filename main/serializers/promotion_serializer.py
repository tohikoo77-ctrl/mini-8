from rest_framework import serializers
from ..models import Promotion


class PromotionSerializer(serializers.ModelSerializer):
    """Promotion serializer"""
    banner_url = serializers.SerializerMethodField()
    is_valid = serializers.SerializerMethodField()
    
    class Meta:
        model = Promotion
        fields = [
            'id', 'name', 'description', 'promo_type', 'discount_value',
            'start_date', 'end_date', 'banner', 'banner_url',
            'is_active', 'is_valid', 'created_at'
        ]
    
    def get_banner_url(self, obj):
        """Banner image URL'ni to'liq qaytaradi"""
        if obj.banner:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.banner.url)
            return obj.banner.url
        return None
    
    def get_is_valid(self, obj):
        """Aksiya hozirgi vaqtda amal qiladimi"""
        return obj.is_valid()