from rest_framework.generics import ListAPIView, RetrieveAPIView
from main.models.product_models import Promotion
from main.serializers.aksiya import PromotionSerializer


class PromotionListAPIView(ListAPIView):
    queryset = Promotion.objects.all().order_by("-created_at")
    serializer_class = PromotionSerializer


class PromotionDetailAPIView(RetrieveAPIView):
    queryset = Promotion.objects.all()
    serializer_class = PromotionSerializer
    lookup_field = "id"
