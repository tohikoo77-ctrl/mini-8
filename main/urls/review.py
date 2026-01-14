from django.urls import path
from main.views.review_view import (
    ReviewListCreateAPIView,
    ReviewDetailAPIView,
    ReviewUpdateAPIView,
    ReviewDeleteAPIView
)

urlpatterns = [
    path('reviews/', ReviewListCreateAPIView.as_view(), name='review-list-create'),
    path('reviews/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('reviews/<int:pk>/update/', ReviewUpdateAPIView.as_view(), name='review-update'),
    path('reviews/<int:pk>/delete/', ReviewDeleteAPIView.as_view(), name='review-delete'),
]
