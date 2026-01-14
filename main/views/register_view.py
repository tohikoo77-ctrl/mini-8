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
            data = serializer.save()  # user yaratilmaydi, faqat OTP yuboriladi
            return Response({
                "success": True,
                "message": "Ro‘yxatdan o‘tildi! Emailga OTP yuborildi.",
                "email": data["email"],
                "username": data["username"]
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

        # OTP topamiz (string bilan filter)
        try:
            otp_obj = (
                Otp.objects
                .filter(extra__username=username, is_exp=False, is_conf=False)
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

        # Agar user hali bazada bo‘lmasa, yaratamiz
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "email": otp_obj.extra["email"],
                "full_name": otp_obj.extra.get("full_name", ""),
                "phone": otp_obj.extra.get("phone", ""),
                "region": otp_obj.extra.get("region", "")
            }
        )

        # Passwordni set qilamiz va active qilamiz
        user.set_password(otp_obj.extra.get("password", "defaultpassword"))
        user.is_active = True
        user.save()

        # OTPni user bilan bog‘lash
        otp_obj.user = user
        otp_obj.save(update_fields=["user"])

        return Response({
            "success": True,
            "message": "OTP muvaffaqiyatli tasdiqlandi!"
        }, status=200)


def index(request):
    return render(request, "index.html")
