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
        ids = request.query_params.get('ids')

        if not ids:
            return Response(
                {"error": "ids query param required"},
                status=status.HTTP_400_BAD_REQUEST
            )


        id_list = ids.split(',')

        products = Product.objects.filter(id__in=id_list)

        serializer = ProductCompareSerializer(products, many=True)
        return Response(serializer.data)
