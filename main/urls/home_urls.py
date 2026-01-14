from django.urls import path
from main.views.home_view import HomePageAPIView

urlpatterns = [
    # Home page API
    path("home/", HomePageAPIView.as_view(), name="home-page"),
]
