import random
from django.core.mail import send_mail
from django.conf import settings

def generate_otp():
    return str(random.randint(100000, 999999))

def send_otp_to_email(email, otp):
    subject = "Tasdiqlash kodi"
    message = f"Sizning 6 xonali tasdiqlash kodingiz: {otp}"

    send_mail(
        subject,
        message,
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False
    )
