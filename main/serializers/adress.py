from rest_framework import serializers
from main.models import UserAddress


class UserAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserAddress
        fields = ["id","title","region","city","street","house","apartment","comment","is_default","created_at",]
        read_only_fields = ["id", "created_at"]

    def create(self, validated_data):
        user = self.request.user
        return UserAddress.objects.create(user=user, **validated_data)
