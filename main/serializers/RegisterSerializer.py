from rest_framework import serializers
from main.models.user_models import User, Otp
from validate_email import validate_email
from main.utils import generate_otp, send_otp_to_email
from django.utils import timezone
import time


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["username", "email", "password", "full_name", "phone", "region"]

    # Username tekshirish
    def validate_username(self, value):
        username = value.strip()
        return username

    # Email tekshirish
    def validate_email(self, value):
        email = value.strip().lower()

        # Faqat formatni tekshirish
        if "@" not in email or "." not in email.split("@")[-1]:
            raise serializers.ValidationError("Email format xato!")

        return email

    # User yaratish + OTP yuborish
    def create(self, validated_data):
        # Foydalanuvchi hali yaratilmaydi
        otp_code = generate_otp()
        otp = Otp.objects.create(
            user=validated_data["username"],
            key=otp_code,
            by="regis",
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


# ==============================
# OTP tekshirish serializer
# ==============================
class VerifyOtpSerializer(serializers.Serializer):
    username = serializers.CharField()
    otp = serializers.CharField()

    def validate(self, data):
        username = data['username']
        otp = data['otp']

        try:
            otp_obj = Otp.objects.get(user=username, key=otp, by="regis")
        except Otp.DoesNotExist:
            raise serializers.ValidationError("OTP noto‘g‘ri yoki mavjud emas!")

        # 3 daqiqa amal qilish muddati
        if not otp_obj.check_date():
            otp_obj.is_exp = True
            otp_obj.save()
            raise serializers.ValidationError("OTP muddati tugagan!")

        # Agar 3 marta xato bo‘lsa
        if otp_obj.is_exp:
            raise serializers.ValidationError("Bu OTP endi ishlamaydi!")

        return data

    def save(self):
        otp_obj = Otp.objects.get(user=self.validated_data['username'], key=self.validated_data['otp'], by="regis")
        otp_obj.confirm()  # Kod tasdiqlanganini belgilaydi

        # User account-ni aktiv qilamiz
        user = User.objects.get(username=otp_obj.user)
        user.is_active = True
        user.save()
        return user
