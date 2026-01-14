from django.urls import path
from main.views.promotion_views import PromotionList, PromotionDetail

urlpatterns = [
    path('promotions/', PromotionList.as_view(), name='promotion-list'),
    path('promotions/<int:id>/', PromotionDetail.as_view(), name='promotion-detail'),
]
