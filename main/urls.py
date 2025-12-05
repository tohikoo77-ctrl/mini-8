from django.urls import path
from main.views.news_view import NewsAPIView


urlpatterns = [
    path('news/', NewsAPIView.as_view()),
]