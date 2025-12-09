from rest_framework import serializers
from main.models.news_models import New, NewsType


class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = New
        fields = '__all__'

# class NewsTypeSerializer(serializers.ModelSerializer):
#     count = serializers.SerializerMethodField()
#     class Meta:
#         model = NewsType
#         fields = '__all__'
#
#         def get_count(self, obj):
#             return obj.news.count()


class NewsTypeSerializer(serializers.ModelSerializer):
    count = serializers.SerializerMethodField()

    class Meta:
        model = NewsType
        fields = '__all__'

    def get_count(self, obj):
        return obj.news.count()

