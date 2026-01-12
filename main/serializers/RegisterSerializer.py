# serializers.py
from rest_framework import serializers
from django.core.mail import send_mail
import random

from main.models import User, Otp


class registerSerializer(serializers.Serializer):
    username = serializers.CharField()
    phone = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        if User.objects.filter(phone=attrs['phone']).exists():
            raise serializers.ValidationError("Bu telefon allaqachon ro‘yxatdan o‘tgan")

        if User.objects.filter(email=attrs['email']).exists():
            raise serializers.ValidationError("Bu email allaqachon ro‘yxatdan o‘tgan")

        return attrs

    def create(self, validated_data):
        # OTP yaratamiz
        otp_code = random.randint(100000, 999999)

        otp = Otp.objects.create(
            key=str(otp_code),
            by="regis",
            extra={
                "username": validated_data["username"],
                "phone": validated_data["phone"],
                "email": validated_data["email"],
                "password": validated_data["password"],
            }
        )

        # Emailga OTP yuborish
        send_mail(
            subject="Tasdiqlash kodi",
            message=f"Sizning OTP kodingiz: {otp_code}",
            from_email="no-reply@example.com",
            recipient_list=[validated_data["email"]],
            fail_silently=False,
        )

        return {"detail": "OTP emailga yuborildi"}





class confirmOtpSerializer(serializers.Serializer):
    otp = serializers.CharField()

    def validate(self, attrs):
        try:
            otp_obj = Otp.objects.get(
                key=attrs["otp"],
                by="regis",
                is_exp=False,
                is_conf=False
            )
        except Otp.DoesNotExist:
            raise serializers.ValidationError("OTP noto‘g‘ri yoki eskirgan")

        if not otp_obj.check_date():
            raise serializers.ValidationError("OTP muddati tugagan")

        attrs["otp_obj"] = otp_obj
        return attrs

    def create(self, validated_data):
        otp = validated_data["otp_obj"]
        data = otp.extra

        user = User.objects.create_user(
            phone=data["phone"],
            password=data["password"],
            username=data["username"],
            email=data["email"],
        )

        otp.user = user
        otp.confirm()

        return user
