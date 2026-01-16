from django.urls import path
from main.views.aksiya import PromotionListAPIView, PromotionDetailAPIView

urlpatterns = [
    path("promotions/",PromotionListAPIView.as_view(),name="promotion-list"),
    path("promotions/<int:id>/",PromotionDetailAPIView.as_view(),name="promotion-detail"),
]
