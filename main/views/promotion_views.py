from rest_framework import generics
from main.models.product_models import Promotion
from main.serializers.promotion_serializer import PromotionSerializer


class PromotionList(generics.ListCreateAPIView):
    """
        Promotion (Aksiya) API

        GET:
        Barcha aksiyalar ro‘yxatini qaytaradi.

        POST:
        Yangi aksiya yaratadi.

        Auth:
        - GET → auth talab qilinmaydi
        - POST → auth talab qilinadi (admin yoki staff)
        """

    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer



class PromotionDetail(generics.RetrieveAPIView):
    """
        Promotion detail API

        GET:
        Bitta aksiyani ID orqali qaytaradi.

        Example:
        GET /api/promotions/{id}/
        """

    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer
 