from django.urls import path
from main.views.news import NewsListApi, NewsDetailApi

urlpatterns = [
    # Yangiliklar ro'yxati
    path('news/', NewsListApi.as_view(), name='news-list'),

    # Bitta yangilikni batafsil ko'rish
    path('news/<int:id>/', NewsDetailApi.as_view(), name='news-detail'),
]
