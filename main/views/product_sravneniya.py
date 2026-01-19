# main/views/product_sravneniya.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from main.models import Product
from main.serializers.product_sravneniya import ProductCompareSerializer


class ProductCompareAPIView(APIView):
    """
    Product comparison API
    Example:
    /products/compare/?ids=1,2,3
    """

    def get(self, request):

        # ids query paramini olish
        print("bu yer ham ishlayabdi")
        ids = request.query_params.get('ids')
        if not ids:
            return Response(
                {"error": "ids query param required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ids ni integer listga aylantirish
        try:
            id_list = [int(i) for i in ids.split(',')]
        except ValueError:
            return Response(
                {"error": "ids must be integers"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Productlarni olish
        products = Product.objects.filter(id__in=id_list)
        if not products.exists():
            return Response(
                {"error": "No products found with these ids"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Serializer
        serializer = ProductCompareSerializer(products, many=True)

        # Comparison object
        comparison = {
            "count": products.count(),
            "ids": [p.id for p in products]
        }

        # Natijani yuborish
        return Response({
            "products": serializer.data,
            "comparison": comparison
        })
