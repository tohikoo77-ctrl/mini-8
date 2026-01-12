from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from main.serializers.RegisterSerializer import registerSerializer, confirmOtpSerializer


class RegisterAPI(APIView):
    def post(self, request):
        serializer = registerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"detail": "OTP emailga yuborildi"},
            status=status.HTTP_200_OK
        )


class VerifyOTPAPI(APIView):
    def post(self, request):
        serializer = confirmOtpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"detail": "User yaratildi"},
            status=status.HTTP_201_CREATED
        )
