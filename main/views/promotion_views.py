from rest_framework import generics
from main.models.product_models import Promotion
from main.serializers.promotion_serializer import PromotionSerializer


class PromotionList(generics.ListCreateAPIView):
    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer



class PromotionDetail(generics.RetrieveAPIView):
    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer
 