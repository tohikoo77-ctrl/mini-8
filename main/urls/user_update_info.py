from django.urls import path
from main.views.user_update_info import UserProfileUpdateView

urlpatterns = [
    path('profile/update/', UserProfileUpdateView.as_view(), name='user-profile'),
]
