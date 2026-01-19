from rest_framework import serializers
from main.models import User


class UserProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "region",
            "phone",
        )
        read_only_fields = ("phone",)
