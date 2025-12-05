from rest_framework.generics import ListAPIView
from main.models.news_models import New
from main.serializers.news_serializr import NewsSerializer


class NewsAPIView(ListAPIView):
    queryset = New.objects.order_by('-id')
    serializer_class = NewsSerializer
