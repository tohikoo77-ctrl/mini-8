from ast import AugLoad

from rest_framework.generics import ListAPIView
from main.models.news_models import New, NewsType
from main.serializers.news_serializer import NewsSerializer, NewsTypeSerializer
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

class NewsAPIView(ListAPIView):
    queryset = New.objects.order_by('-id')
    serializer_class = NewsSerializer


class NewsTypeAPIView(ListAPIView):
    queryset = NewsType.objects.all()
    serializer_class = NewsTypeSerializer



# class NewsFilterView(APIView):
#     permission_classes = [AllowAny]
#
#     def get(self, request):
#         data = request.data
#         news = News.objects.filter(Q(type=data['type']))










