from rest_framework import generics
from ..models.product_models import Promotion
from ..serializers import PromotionSerializer


class PromotionList(generics.ListCreateAPIView):
    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer



class PromotionDetail(generics.RetrieveAPIView):
    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer
