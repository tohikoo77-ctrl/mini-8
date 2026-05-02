from rest_framework import serializers
from main.models.user_models import User, Otp
from main.utils import generate_otp, send_otp_to_email


class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    phone = serializers.CharField()
    full_name = serializers.CharField()
    region = serializers.CharField()
    password = serializers.CharField(write_only=True, min_length=6)
    confirm_password = serializers.CharField(write_only=True, min_length=6)

    def validate_email(self, value):
        email = value.strip().lower()
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("Bu email allaqachon ro‘yxatdan o‘tgan")
        return email

    def validate(self, attrs):
        # password match
        if attrs["password"] != attrs["confirm_password"]:
            raise serializers.ValidationError({
                "confirm_password": "Parollar mos kelmadi"
            })

        # optional: clean fields
        attrs["full_name"] = attrs["full_name"].strip()
        attrs["phone"] = attrs["phone"].strip()
        attrs["region"] = attrs["region"].strip()

        return attrs

    def create(self, validated_data):
        otp_code = generate_otp(4)

        # eski OTP larni bekor qilamiz
        Otp.objects.filter(
            by="regis",
            is_exp=False,
            extra__phone=validated_data["phone"]
        ).update(is_exp=True)

        # Yangi OTP yaratish
        Otp.objects.create(
            user=None,  # User hali yo‘q
            key=otp_code,
            by="regis",
            extra={
                "email": validated_data["email"],
                "password": validated_data["password"],
                "full_name": validated_data["full_name"],
                "phone": validated_data["phone"],
                "region": validated_data["region"],
            }
        )

        # OTP emailga yuborish
        send_otp_to_email(validated_data["email"], otp_code)

        return {
            "full_name": validated_data["full_name"],
            "email": validated_data["email"],
            "message": "OTP emailga yuborildi"
        }

# ==============================
# OTP tekshirish serializer
# ==============================
class VerifyOtpSerializer(serializers.Serializer):
    full_name = serializers.CharField()
    otp = serializers.CharField()

    def validate(self, data):
        try:
            otp_obj = Otp.objects.get(
                by="regis",
                key=data["otp"],
                is_exp=False,
                extra__full_name=data["full_name"]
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
            extra__full_name=self.validated_data["full_name"]
        )

        data = otp_obj.extra

        # User yaratish
        user = User.objects.create_user(
            email=data["email"],
            password=data["password"],
            full_name=data["full_name"],
            phone=data["phone"],
            region=data["region"],
            is_active=True
        )

        # OTPni user bilan bog‘lash va confirm qilish
        otp_obj.user = user
        otp_obj.confirm()

        return user
