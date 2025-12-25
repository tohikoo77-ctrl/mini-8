from rest_framework import serializers
from ..models.product_models import LikedProduct


class LikedProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = LikedProduct
        fields = "__all__"
        read_only_fields = ("author",)
