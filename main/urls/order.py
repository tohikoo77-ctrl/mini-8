from django.urls import path
from main.views.order_viwes import CreateOrderAPIView

urlpatterns = [
    path('orders/create/', CreateOrderAPIView.as_view(), name='create-order'),
]
