from rest_framework import status, permissions, generics
from rest_framework.response import Response
from django.contrib.auth.models import User
from main.serializers import ChangePasswordSerializer


class ChangePasswordView(generics.UpdateAPIView):
    """
        Change Password API

        PUT /api/change-password/

        Auth required: Ha (Foydalanuvchi ro‘yxatdan o‘tgan bo‘lishi kerak)

        Request body:
        {
            "old_password": "string",  # Hozirgi parol
            "new_password": "string"   # Yangi parol
        }

        Response:
        200 OK
        {
            "detail": "Parol muvaffaqiyatli yangilandi"
        }

        400 Bad Request (xatoliklar):
        {
            "old_password": ["Wrong password."]  # Agar eski parol noto‘g‘ri bo‘lsa
        }

        Notes:
        - Foydalanuvchi faqat o‘z parolini o‘zgartirishi mumkin
        """
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ChangePasswordSerializer

    def get_object(self):
        return self.request.user

    def update(self, request, *args, **kwargs):
        user = self.get_object()
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            if not user.check_password(serializer.validated_data["old_password"]):
                return Response(
                    {"old_password": ["Wrong password."]},
                    status=status.HTTP_400_BAD_REQUEST
                )

            user.set_password(serializer.validated_data["new_password"])
            user.save()

            return Response(
                {"detail": "Parol muvaffaqiyatli yangilandi"},
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)