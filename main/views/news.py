from rest_framework.generics import ListAPIView, RetrieveAPIView
from main.models.news_models import New
from main.serializers.news import NewsListSerializer, NewsDetailSerializer



class NewsListApi(ListAPIView):
    queryset = New.objects.all().order_by("-created_at")
    serializer_class = NewsListSerializer


class NewsDetailApi(RetrieveAPIView):
    queryset = New.objects.all()
    serializer_class = NewsDetailSerializer
    lookup_field = "id"
