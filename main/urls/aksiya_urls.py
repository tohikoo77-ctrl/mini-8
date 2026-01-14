from django.urls import path
from main.views.aksiya import PromotionListAPIView, PromotionDetailAPIView

urlpatterns = [
    # Aksiya (Promotion) ro'yxati
    path(
        "promotions/",
        PromotionListAPIView.as_view(),
        name="promotion-list"
    ),

    # Bitta aksiya detali
    path(
        "promotions/<int:id>/",
        PromotionDetailAPIView.as_view(),
        name="promotion-detail"
    ),
]
