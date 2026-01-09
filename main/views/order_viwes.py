from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from main.models import Order, OrderItem, Product
from django.shortcuts import get_object_or_404

class CreateOrderAPIView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        items = request.data.get("items", [])

        if not items:
            return Response({"error": "Items list is empty"}, status=400)

        order = Order.objects.create(customer=user)

        for item in items:
            # get_object_or_404 bilan tekshiradi, mavjud bo‘lmasa 404 qaytaradi
            product = Product.objects.filter(id=item["product_id"]).first()
            if not product:
                return Response(
                    {"error": f"Product with id={item['product_id']} mavjud emas"},
                    status=400
                )

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item["quantity"],
                price_at_purchase=product.price
            )

        return Response({"message": "Buyurtma qabul qilindi", "order_id": order.id})
