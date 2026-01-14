from rest_framework import generics
from rest_framework.viewsets import ModelViewSet
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response
from rest_framework.views import APIView
from main.serializers import review_serializer

from main.models.product_models import LikedProduct
from main.serializers.likedproduct_crud_serializer import LikedProductSerializer

# list + create  (get, post)
class LikedProductViewSetAPI(ModelViewSet):
    """
            Liked Products (Wishlist) API

            list:
            GET /api/liked-products/
            Foydalanuvchining like (wishlist) qilgan mahsulotlari ro‘yxatini qaytaradi.

            create:
            POST /api/liked-products/
            Mahsulotni wishlist (liked products) ga qo‘shadi.

            ...
            Faqat authenticated userlar uchun.
            Har bir user faqat o‘z wishlistini ko‘radi.
            """
    queryset = LikedProduct.objects.all()
    serializer_class = LikedProductSerializer

    
    def post(self, request, *args, **kwargs):
        serializer = review_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(author=self.request.user)
        else:
            raise PermissionDenied("Review yaratish uchun ro'yxatdan o'tgan bo'lishingiz kerak")
        serializer.save(author=self.request.user)
