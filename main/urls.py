from django.urls import path
from .views.otziv_crud_view import ReviewListCreateView, ReviewDetailView
from .views.promotion_views import PromotionList, PromotionDetail

urlpatterns = [
    path('reviews/', ReviewListCreateView.as_view(), name='review-list'),
    path('reviews/<int:pk>/', ReviewDetailView.as_view(), name='review-detail'),
    path('promotions/', PromotionList.as_view(), name='promotion-list'),
    path('promotions/<int:pk>/', PromotionDetail.as_view(), name='promotion-detail'),
]