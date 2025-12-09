from rest_framework import generics
from main.models import Promotion
from main.serializers.promotion_serializer import AksiyaSerializer


class PromotionList(generics.ListCreateAPIView):
    queryset = Promotion.objects.all()
    serializer_class = AksiyaSerializer

class PromotionDetail(generics.RetrieveAPIView):
    queryset = Promotion.objects.all()
    serializer_class = AksiyaSerializer