from rest_framework import serializers
from main.models.product_models import Promotion


class PromotionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Promotion
        fields = ["id", "name", "description", "promo_type", "discount_value", "start_date", "end_date", "banner"]


