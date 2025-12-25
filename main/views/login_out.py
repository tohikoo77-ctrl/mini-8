from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from main.serializers.login import SendOTPSerializer,  VerifyOTPSerializer, PasswordResetRequestSerializer, PasswordResetConfirmSerializer
from main.models import Otp


class SendOTPView(APIView):
    """OTP yuborish (login uchun)"""
    
    def post(self, request):
        serializer = SendOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        
        # test uchun kodni qaytaramiz (production da o'chirish kerak!)
        if hasattr(request, 'test_mode'):
            otp = Otp.objects.get(id=result['otp_id'])
            result['test_code'] = otp.key
        
        return Response(result, status=status.HTTP_200_OK)


class LoginView(APIView):
    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]
        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            "message": "Kirish muvaffaqiyatli!",
            "token": token.key,
            "user": {
                "email": user.email,
                "full_name": user.full_name
            }
        })



class LogoutView(APIView):
    """Tizimdan chiqish"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        request.user.auth_token.delete()
        return Response({
            "message": "Chiqish muvaffaqiyatli!"
        }, status=status.HTTP_200_OK)


class PasswordResetRequestView(APIView):
    """Parol tiklash uchun OTP yuborish"""
    
    def post(self, request):
        serializer = PasswordResetRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        
        user = serializer.validated_data['phone']
        latest_otp = Otp.objects.filter(user__phone=user, by="forget").latest('created')
        
        return Response({ "message": result['message'], "test_code": latest_otp.key }, status=status.HTTP_200_OK)


class PasswordResetConfirmView(APIView):
    """Yangi parolni o'rnatish"""
    
    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        return Response({"message": "Parol muvaffaqiyatli o'zgartirildi!","phone": user.phone}, status=status.HTTP_200_OK)