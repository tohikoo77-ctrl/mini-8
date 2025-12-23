import random
from django.core.mail import send_mail
from django.conf import settings

# OTP yaratish funksiyasi
def generate_otp(length=6):
    return ''.join([str(random.randint(0, 9)) for _ in range(length)])

# Emailga OTP yuborish funksiyasi
def send_otp_to_email(email, code):
    subject = "Your OTP Code"
    message = f"Sizning OTP kodingiz: {code}"
    from_email = settings.EMAIL_HOST_USER
    send_mail(subject, message, from_email, [email], fail_silently=False)
