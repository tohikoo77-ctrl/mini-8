from django.urls import path
from main.views.news_view import NewsAPIView, NewsTypeAPIView

urlpatterns = [
    path('news/', NewsAPIView.as_view()),
    path('newstype/', NewsTypeAPIView.as_view())
]