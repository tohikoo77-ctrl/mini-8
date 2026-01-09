from rest_framework import serializers
from rest_framework.views import APIView

from main.models import Order, OrderItem, Product

class OrderItemCreateSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    quantity = serializers.FloatField()

class OrderCreateSerializer(serializers.Serializer):
    items = OrderItemCreateSerializer(many=True)

    def create(self, validated_data):
        user = self.context["request"].user
        items_data = validated_data["items"]

        # 1️⃣ Order yaratish
        order = Order.objects.create(customer=user)

        # 2️⃣ OrderItem larni yaratish
        for item in items_data:
            product = Product.objects.get(id=item["product_id"])

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item["quantity"],
                price_at_purchase=product.price
            )

        return order



from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

class CreateOrderAPIView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
