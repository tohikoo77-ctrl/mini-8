from rest_framework import serializers
from main.models.user_models import User, Otp
from main.utils import generate_otp, send_otp_to_email


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=6)
    full_name = serializers.CharField(required=False, allow_blank=True)
    phone = serializers.CharField(required=False, allow_blank=True)
    region = serializers.CharField(required=False, allow_blank=True)

    def validate_username(self, value):
        return value.strip()

    def validate_email(self, value):
        email = value.strip().lower()
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("Bu email allaqachon ro‘yxatdan o‘tgan")
        return email

    def create(self, validated_data):
        otp_code = generate_otp()

        # eski OTP larni bekor qilamiz
        Otp.objects.filter(
            by="regis",
            is_exp=False,
            extra__username=validated_data["username"]
        ).update(is_exp=True)

        # Yangi OTP yaratish
        Otp.objects.create(
            user=None,  # User hali yo‘q
            key=otp_code,
            by="regis",
            extra={
                "username": validated_data["username"],
                "email": validated_data["email"],
                "password": validated_data["password"],
                "full_name": validated_data.get("full_name", ""),
                "phone": validated_data.get("phone", ""),
                "region": validated_data.get("region", ""),
            }
        )

        # OTP emailga yuborish
        send_otp_to_email(validated_data["email"], otp_code)

        return {
            "username": validated_data["username"],
            "email": validated_data["email"],
            "message": "OTP emailga yuborildi"
        }

# ==============================
# OTP tekshirish serializer
# ==============================
class VerifyOtpSerializer(serializers.Serializer):
    username = serializers.CharField()
    otp = serializers.CharField()

    def validate(self, data):
        try:
            otp_obj = Otp.objects.get(
                by="regis",
                key=data["otp"],
                is_exp=False,
                extra__username=data["username"]
            )
        except Otp.DoesNotExist:
            raise serializers.ValidationError("OTP noto‘g‘ri yoki mavjud emas")

        # 3 daqiqa muddati tekshirish
        if not otp_obj.check_date():
            raise serializers.ValidationError("OTP muddati tugagan")

        return data

    def save(self):
        otp_obj = Otp.objects.get(
            by="regis",
            key=self.validated_data["otp"],
            extra__username=self.validated_data["username"]
        )

        data = otp_obj.extra

        # User yaratish
        user = User.objects.create_user(
            username=data["username"],
            email=data["email"],
            password=data["password"],
            full_name=data.get("full_name", ""),
            phone=data.get("phone", ""),
            region=data.get("region", ""),
            is_active=True
        )

        # OTPni user bilan bog‘lash va confirm qilish
        otp_obj.user = user
        otp_obj.confirm()

        return user
