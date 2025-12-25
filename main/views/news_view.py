from rest_framework.generics import (ListAPIView, CreateAPIView, RetrieveAPIView,
    UpdateAPIView, DestroyAPIView)
from main.models.news_models import New, NewsType
from main.serializers.news_serializer import NewsSerializer, NewsTypeSerializer
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Q


class NewsAPIView(ListAPIView):
    queryset = New.objects.order_by('-id')
    serializer_class = NewsSerializer


class NewsTypeAPIView(ListAPIView):
    queryset = NewsType.objects.all()
    serializer_class = NewsTypeSerializer



class NewsFilterView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        news_type = request.query_params.get('type', None)

        queryset = New.objects.all()

        if news_type:
            queryset = queryset.filter(Q(new_type=news_type))

        serializer = NewsSerializer(queryset, many=True)
        return Response(serializer.data)

class NewsTypeListAPIView(ListAPIView):
    queryset = NewsType.objects.all()
    serializer_class = NewsTypeSerializer


class NewsTypeCreateAPIView(CreateAPIView):
    queryset = NewsType.objects.all()
    serializer_class = NewsTypeSerializer


class NewsTypeDetailAPIView(RetrieveAPIView):
    queryset = NewsType.objects.all()
    serializer_class = NewsTypeSerializer


class NewsTypeUpdateAPIView(UpdateAPIView):
    queryset = NewsType.objects.all()
    serializer_class = NewsTypeSerializer


class NewsTypeDeleteAPIView(DestroyAPIView):
    queryset = NewsType.objects.all()
    serializer_class = NewsTypeSerializer

class NewsListAPIView(ListAPIView):
    queryset = New.objects.all()
    serializer_class = NewsSerializer

class NewsCreateAPIView(CreateAPIView):
    queryset = New.objects.all()
    serializer_class = NewsSerializer


class NewsDetailAPIView(RetrieveAPIView):
    queryset = New.objects.all()
    serializer_class = NewsSerializer


class NewsUpdateAPIView(UpdateAPIView):
    queryset = New.objects.all()
    serializer_class = NewsSerializer


class NewsDeleteAPIView(DestroyAPIView):
    queryset = New.objects.all()
    serializer_class = NewsSerializer








