from rest_framework import serializers
from main.models.user_models import User, Otp
from validate_email import validate_email
from main.utils import generate_otp, send_otp_to_email
import time


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["username", "email", "password", "full_name", "phone", "region"]

    # Username tekshirish
    def validate_username(self, value):
        username = value.strip()
        if User.objects.filter(username=username).exists():
            raise serializers.ValidationError("Bu username band!")
        return username

    # Email tekshirish
    def validate_email(self, value):
        email = value.strip().lower()

        # Bazada bor-yo‘qligini tekshirish
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("Bu email allaqachon ro‘yxatdan o‘tgan!")

        # Spamdan himoya
        time.sleep(1)

        # Email haqiqiyligini tekshirish
        try:
            is_valid = validate_email(
                email,
                check_regex=True,
                check_mx=True,
                verify=False,
                smtp_timeout=10
            )
        except Exception:
            is_valid = False

        if not is_valid:
            raise serializers.ValidationError("Bunday email mavjud emas! Haqiqiy email kiriting.")

        return email

    # User yaratish + OTP yuborish
    def create(self, validated_data):
        password = validated_data.pop("password")

        # User ni yaratamiz
        user = User.objects.create(**validated_data)
        user.set_password(password)
        user.save()

        # OTP yaratamiz
        otp_code = generate_otp()

        # OTP modelga yozamiz
        Otp.objects.create(
            user=user.username,  # Senda CharField bo‘lgani uchun username yozamiz
            key=otp_code,
            by="regis",
            extra={"email": user.email}
        )

        # Emailga yuboramiz
        send_otp_to_email(user.email, otp_code)

        return user
