from django.urls import path
from main.views.review_view import *
from main.views.news_view import( NewsAPIView, NewsTypeAPIView, NewsFilterView, # NewsType CRUD
    NewsTypeListAPIView,
    NewsTypeCreateAPIView,
    NewsTypeDetailAPIView,
    NewsTypeUpdateAPIView,
    NewsTypeDeleteAPIView,

    # News CRUD
    NewsListAPIView,
    NewsCreateAPIView,
    NewsDetailAPIView,
    NewsUpdateAPIView,
    NewsDeleteAPIView,)

urlpatterns = [
    path('news/', NewsAPIView.as_view()),
    path('newstype/', NewsTypeAPIView.as_view()),

    ##########
    path('news/filter/', NewsFilterView.as_view(), name='news-filter'),
# NEWSTYPE CRUD
    # ------------------------------
    path('news-type/', NewsTypeListAPIView.as_view(), name='news-type-list'),
    path('news-type/create/', NewsTypeCreateAPIView.as_view(), name='news-type-create'),
    path('news-type/<int:pk>/detail/', NewsTypeDetailAPIView.as_view(), name='news-type-detail'),
    path('news-type/<int:pk>/update/', NewsTypeUpdateAPIView.as_view(), name='news-type-update'),
    path('news-type/<int:pk>/delete/', NewsTypeDeleteAPIView.as_view(), name='news-type-delete'),

    # ------------------------------
    # NEWS CRUD
    # ------------------------------
    path('crud/news/', NewsListAPIView.as_view(), name='crud-news-list'),
    path('crud/news/create/', NewsCreateAPIView.as_view(), name='crud-news-create'),
    path('crud/news/<int:pk>/detail/', NewsDetailAPIView.as_view(), name='crud-news-detail'),
    path('crud/news/<int:pk>/update/', NewsUpdateAPIView.as_view(), name='crud-news-update'),
    path('crud/news/<int:pk>/delete/', NewsDeleteAPIView.as_view(), name='crud-news-delete'),
]



################ review crud#######

urlpatterns += [
    path('reviews/', ReviewListCreateAPIView.as_view(), name='review-list'),
    path('reviews/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('reviews/<int:pk>/update/', ReviewUpdateAPIView.as_view(), name='review-update'),
    path('reviews/<int:pk>/delete/', ReviewDeleteAPIView.as_view(), name='review-delete'),
]