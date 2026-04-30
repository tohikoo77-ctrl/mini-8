from rest_framework import serializers
from main.models.news_models import New, NewsImage, NewsComment, NewsType


class NewsTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsType
        fields = ["id", "name"]
        ref_name = "NewsTypeV1" 

class NewsImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsImage
        fields = ["id", "image"]


class NewsCommentSerializer(serializers.ModelSerializer):
    author_full_name = serializers.CharField(source="author.full_name", read_only=True)

    class Meta:
        model = NewsComment
        fields = ["id", "author_full_name", "content", "created_at"]


class NewsListSerializer(serializers.ModelSerializer):
    class Meta:
        model = New
        fields = ["id", "title", "short_desc", "image", "created_at"]

class NewsDetailSerializer(serializers.ModelSerializer):
    extra_images = NewsImageSerializer(many=True)
    comments = NewsCommentSerializer(many=True)
    new_type = NewsTypeSerializer()

    class Meta:
        model = New
        fields = [ "id", "title", "description", "short_desc", "image", "new_type", "created_at", "updated_at", "extra_images", "comments",]



