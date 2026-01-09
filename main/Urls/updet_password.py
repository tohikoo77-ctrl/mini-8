from django.urls import path
from main.views.update_password import ChangePasswordView

urlpatterns = [
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
]
