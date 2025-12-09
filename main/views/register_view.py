from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from main.serializers.RegisterSerializer import RegisterSerializer
from main.models.user_models import Otp, User


class RegisterAPI(APIView):
    """
    Ro'yxatdan o'tish:
    POST /register/
    {
        "username": "javlon",
        "email": "test@gmail.com",
        "password": "123456",
        "full_name": "Javlon",
        "phone": "+998901234567",
        "region": "Toshkent"
    }
    """

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            return Response({
                "success": True,
                "message": "Ro‘yxatdan o‘tildi! Emailga OTP yuborildi.",
                "email": user.email,
                "username": user.username
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class VerifyOTPAPI(APIView):
    """
    OTP Tasdiqlash:
    POST /verify-otp/
    {
        "username": "javlon",
        "otp": "123456"
    }
    """

    def post(self, request):
        username = request.data.get("username")
        otp = request.data.get("otp")

        if not username or not otp:
            return Response({"error": "Username va OTP talab qilinadi!"}, status=400)

        # OTP topamiz
        try:
            otp_obj = (
                Otp.objects
                .filter(user=username, is_exp=False, is_conf=False)
                .latest("created")
            )
        except Otp.DoesNotExist:
            return Response({"error": "OTP topilmadi yoki muddati tugagan!"}, status=404)

        # Vaqt tugagan bo‘lsa → exp
        if not otp_obj.check_date():
            otp_obj.is_exp = True
            otp_obj.save(update_fields=['is_exp'])
            return Response({"error": "OTP muddati tugagan!"}, status=400)

        # Noto‘g‘ri bo‘lsa → tries++
        if otp_obj.key != otp:
            otp_obj.increment_tries()
            return Response({"error": "Noto‘g‘ri OTP!"}, status=400)

        # To‘g‘ri bo‘lsa → tasdiqlaymiz
        otp_obj.confirm()

        # Foydalanuvchini active qilamiz (xohlasang o‘chirish mumkin)
        user = User.objects.get(username=username)
        user.is_active = True
        user.save(update_fields=['is_active'])

        return Response({
            "success": True,
            "message": "OTP muvaffaqiyatli tasdiqlandi!"
        }, status=200)



def index(request):
    return render(request, "index.html")
