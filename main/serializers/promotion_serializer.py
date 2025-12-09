from rest_framework import serializers
from main.models import Aksiya

class AksiyaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aksiya
        fields = "__all__"