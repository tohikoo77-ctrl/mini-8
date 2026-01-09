from rest_framework import serializers
from main.models import Review

class reviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'
