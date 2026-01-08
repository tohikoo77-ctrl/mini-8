from rest_framework import serializers
from django.contrib.auth import get_user_model
import random
from main.models import Otp
from main.utils import generate_otp, send_otp_to_email


User = get_user_model()


class SendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Bunday email bilan foydalanuvchi topilmadi!")
        return value

    def create(self, validated_data):
        email = validated_data["email"]
        user = User.objects.get(email=email)

        if not user.is_active:
            raise serializers.ValidationError("Akkaunt bloklangan!")

        # eski login OTP larni yopamiz
        Otp.objects.filter(
            user=user,
            by="login",
            is_exp=False
        ).update(is_exp=True)

        code = str(random.randint(100000, 999999))

        otp = Otp.objects.create(
            user=user,
            key=code,
            by="login"
        )

        # bu yerda email yuboriladi
        
        def send_code(self, validated_data):
            otp_code = generate_otp()
            otp = Otp.objects.create(
                user=validated_data["username"],
                key=otp_code,
                by="login",
                extra={
                    "email": validated_data["email"],
                    "password": validated_data["password"],
                    "full_name": validated_data.get("full_name", ""),
                    "phone": validated_data.get("phone", ""),
                    "region": validated_data.get("region", "")
                }
            )

            send_otp_to_email(validated_data["email"], otp_code)
            return {"username": validated_data["username"], "email": validated_data["email"]}

        return {
            "message": "Tasdiqlash kodi emailingizga yuborildi!",
            "otp_id": otp.id
        }


class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=6)

    def validate(self, data):
        email = data.get("email")
        code = data.get("code")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("Foydalanuvchi topilmadi!")

        try:
            otp = Otp.objects.filter(
                user=user,
                by="login",
                is_exp=False,
                is_conf=False
            ).latest("created")
        except Otp.DoesNotExist:
            raise serializers.ValidationError("OTP topilmadi yoki muddati o'tgan!")

        if not otp.check_date():
            raise serializers.ValidationError("OTP muddati tugagan!")

        if otp.key != code:
            otp.increment_tries()
            raise serializers.ValidationError("Kod noto'g'ri!")

        otp.confirm()
        data["user"] = user
        return data


class PasswordResetRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Bunday email topilmadi!")
        return value

    def create(self, validated_data):
        email = validated_data["email"]
        user = User.objects.get(email=email)

        Otp.objects.filter(
            user=user,
            by="forget",
            is_exp=False
        ).update(is_exp=True)

        code = str(random.randint(100000, 999999))

        otp = Otp.objects.create(
            user=user,
            key=code,
            by="forget"
        )

        # send_email(email, f"Parol tiklash kodi: {code}")

        return {
            "message": "Parol tiklash kodi emailingizga yuborildi!"
        }


class PasswordResetConfirmSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=6)
    new_password = serializers.CharField(min_length=6, write_only=True)

    def validate(self, data):
        email = data["email"]
        code = data["code"]

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("Foydalanuvchi topilmadi!")

        try:
            otp = Otp.objects.filter(
                user=user,
                by="forget",
                is_exp=False,
                is_conf=False
            ).latest("created")
        except Otp.DoesNotExist:
            raise serializers.ValidationError("OTP topilmadi yoki eskirgan!")

        if not otp.check_date():
            raise serializers.ValidationError("OTP muddati tugagan!")

        if otp.key != code:
            otp.increment_tries()
            raise serializers.ValidationError("Kod noto'g'ri!")

        otp.confirm()
        data["user"] = user
        return data

    def save(self):
        user = self.validated_data["user"]
        password = self.validated_data["new_password"]
        user.set_password(password)
        user.save()
        return user
