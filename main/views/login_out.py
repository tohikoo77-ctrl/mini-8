from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from main.serializers.login import SendOTPSerializer,  VerifyOTPSerializer, PasswordResetRequestSerializer, PasswordResetConfirmSerializer
from main.models import Otp
from django.conf import settings

# --- ДОБАВЛЕНО ДЛЯ SWAGGER ---
from drf_yasg.utils import swagger_auto_schema
# -----------------------------

class SendOTPView(APIView):
    """
    Login uchun OTP yuborish
    """
    @swagger_auto_schema(request_body=SendOTPSerializer)
    def post(self, request):
        serializer = SendOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()

        response = {
            "message": result["message"]
        }

        # Faqat TEST uchun
        if settings.DEBUG:
            otp = Otp.objects.get(id=result["otp_id"])
            response["test_code"] = otp.key

        return Response(response, status=status.HTTP_200_OK)

class LoginView(APIView):
    """
    OTP orqali login
    """
    @swagger_auto_schema(request_body=VerifyOTPSerializer) 
    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]
        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            "message": "Kirish muvaffaqiyatli!",
            "token": token.key,
            "user": {
                "id": user.id,
                "email": user.email,
                "full_name": user.full_name
            }
        }, status=status.HTTP_200_OK)

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(responses={200: "Chiqish muvaffaqiyatli!"})
    def post(self, request):
        request.user.auth_token.delete()
        return Response(
            {"message": "Chiqish muvaffaqiyatli!"},
            status=status.HTTP_200_OK
        )

class PasswordResetRequestView(APIView):
    """
    Parolni tiklash uchun OTP yuborish
    """
    @swagger_auto_schema(request_body=PasswordResetRequestSerializer)
    def post(self, request):
        serializer = PasswordResetRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()

        response = {
            "message": result["message"]
        }

        if settings.DEBUG:
            email = serializer.validated_data["email"]
            otp = Otp.objects.filter(
                user__email=email,
                by="forget"
            ).latest("created")
            response["test_code"] = otp.key

        return Response(response, status=status.HTTP_200_OK)

class PasswordResetConfirmView(APIView):
    """
    OTP orqali yangi parol o'rnatish
    """
    @swagger_auto_schema(request_body=PasswordResetConfirmSerializer) 
    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response({
            "message": "Parol muvaffaqiyatli o‘zgartirildi!",
            "email": user.email
        }, status=status.HTTP_200_OK)