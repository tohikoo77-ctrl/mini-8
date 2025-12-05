from rest_framework.generics import ListAPIView
from main.models.news_models import New, NewsType
from main.serializers.news_serializer import NewsSerializer, NewsTypeSerializer


class NewsAPIView(ListAPIView):
    queryset = New.objects.order_by('-id')
    serializer_class = NewsSerializer


class NewsTypeAPIView(ListAPIView):
    queryset = NewsType.objects.all()
    serializer_class = NewsTypeSerializer





