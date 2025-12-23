

from django.urls import path
from main.views.news_view import NewsAPIView, NewsTypeAPIView
from main.views.register_view import RegisterAPI, VerifyOTPAPI,index



urlpatterns = [
    path('news/', NewsAPIView.as_view()),
    path('newstype/', NewsTypeAPIView.as_view()),
    path('regis/', RegisterAPI.as_view(), name='register'),
    path('Otp/', VerifyOTPAPI.as_view(), name='Otp'),
    path("", index , name="home")

]


