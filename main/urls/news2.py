from django.urls import path
from main.views.news_view import (
    NewsAPIView, NewsTypeAPIView, NewsFilterView,
    NewsTypeListAPIView, NewsTypeCreateAPIView, NewsTypeDetailAPIView,
    NewsTypeUpdateAPIView, NewsTypeDeleteAPIView,
    NewsListAPIView, NewsCreateAPIView, NewsDetailAPIView,
    NewsUpdateAPIView, NewsDeleteAPIView
)

urlpatterns = [
    # ------------------ News ------------------
    path('news/', NewsAPIView.as_view(), name='news-list'),
    path('news/list/', NewsListAPIView.as_view(), name='news-list-all'),
    path('news/create/', NewsCreateAPIView.as_view(), name='news-create'),
    path('news/<int:pk>/', NewsDetailAPIView.as_view(), name='news-detail'),
    path('news/<int:pk>/update/', NewsUpdateAPIView.as_view(), name='news-update'),
    path('news/<int:pk>/delete/', NewsDeleteAPIView.as_view(), name='news-delete'),

    # ------------------ News Type ------------------
    path('news-types/', NewsTypeAPIView.as_view(), name='news-type-list'),
    path('news-types/list/', NewsTypeListAPIView.as_view(), name='news-type-list-all'),
    path('news-types/create/', NewsTypeCreateAPIView.as_view(), name='news-type-create'),
    path('news-types/<int:pk>/', NewsTypeDetailAPIView.as_view(), name='news-type-detail'),
    path('news-types/<int:pk>/update/', NewsTypeUpdateAPIView.as_view(), name='news-type-update'),
    path('news-types/<int:pk>/delete/', NewsTypeDeleteAPIView.as_view(), name='news-type-delete'),

    # ------------------ News Filter ------------------
    path('news/filter/', NewsFilterView.as_view(), name='news-filter'),
]
