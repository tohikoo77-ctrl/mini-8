from django.urls import path
from main.views.adress import UserAddressListCreateAPIView, UserAddressDetailAPIView

urlpatterns = [
    path("addresses/", UserAddressListCreateAPIView.as_view(), name="user-address-list-create"),
    path("addresses/<int:id>/", UserAddressDetailAPIView.as_view(), name="user-address-detail"),
]
