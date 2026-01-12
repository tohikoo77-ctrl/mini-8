from django.urls import path
from main.views.adress import (
    UserAddressListCreateAPIView,
    UserAddressDetailAPIView,
)
print('12')
urlpatterns = [
    # Address list + create
    path(
        "addresses/",
        UserAddressListCreateAPIView.as_view(),
        name="user-address-list-create"
    ),

    # Address detail (get, put, patch, delete)
    path(
        "addresses/<int:id>/",
        UserAddressDetailAPIView.as_view(),
        name="user-address-detail"
    ),
]
