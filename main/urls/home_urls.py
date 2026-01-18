from django.urls import path
from main.views.home_view import HomePageAPIView

urlpatterns = [
    path("home/", HomePageAPIView.as_view(), name="home-page"),
]
