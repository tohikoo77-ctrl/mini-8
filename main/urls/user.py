from django.urls import path
from main.views.user_views import UserProfileUpdateAPIView

urlpatterns = [
    path('profile/', UserProfileUpdateAPIView.as_view(), name='user-profile'),
]
