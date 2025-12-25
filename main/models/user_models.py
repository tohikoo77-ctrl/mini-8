from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone




class CustomUserManager(BaseUserManager):
    def create_user(self, phone, password=None, **extra_fields):
        if not phone:
            raise ValueError("Telefon raqam majburiy")

        user = self.model(
            phone=phone,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user


    def create_superuser(self, phone, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        return self.create_user(phone, password, **extra_fields)



class User(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=100, unique=True, verbose_name=("Username"))
    email = models.EmailField(unique=True, verbose_name=("Email"))
    full_name = models.CharField(max_length=200, blank=True, null=True, verbose_name=("Full Name"))
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name=("Telefon raqam"))
    region = models.CharField(max_length=100, blank=True, null=True, verbose_name=_("Hudud"))

    is_staff = models.BooleanField(default=False, )
    is_active = models.BooleanField(default=True, )
    date_joined = models.DateTimeField(default=timezone.now)

    objects = CustomUserManager()

    USERNAME_FIELD = "phone"
    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["email"]

    def __str__(self):
        if self.full_name:
            return self.full_name
        return self.phone


 


class Otp(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="otps")
class Otp(models.Model):
    user = models.CharField(max_length=100)
    key = models.CharField(max_length=15)
    tries = models.SmallIntegerField(default=0)

    by = models.CharField(max_length=10, choices=[
        ("login", "Logindan"),
        ("regis", "Registerdan"),
        ("forget", "Parol tiklash")
    ])

    extra = models.JSONField(default=dict)

    is_exp = models.BooleanField(default=False)   
    is_conf = models.BooleanField(default=False)  

    created = models.DateTimeField(auto_now_add=True)


    def check_date(self):
        """OTP muddati 3 daqiqa"""
        now = timezone.now()
        if (now - self.created).total_seconds() >= 180:
            self.is_exp = True
            self.save(update_fields=["is_exp"])
            return False
        return True
    def check_date(self):
        """3 minut amal qilish"""
        now = timezone.now()
        return (now - self.created).total_seconds() < 3 * 60


    def increment_tries(self):
        """3 marta noto'g'ri kiritsa bloklanadi"""
        self.tries += 1
        if self.tries >= 3:
            self.is_exp = True
        self.save(update_fields=["tries", "is_exp"])


    def confirm(self):
        """Kod tasdiqlansa"""
        self.is_conf = True
        self.is_exp = True
        self.save(update_fields=["is_conf", "is_exp"])

        """Xato 3 martaga yetganda exp bo‘ladi"""
        self.tries += 1
        if self.tries >= 3:
            self.is_exp = True
        self.save(update_fields=['tries', 'is_exp'])

    def confirm(self):
        """Kod tasdiqlandi"""
        self.is_conf = True
        self.is_exp = True
        self.save(update_fields=['is_conf', 'is_exp'])

    def save(self, *args, **kwargs):
        if self.is_conf:
            self.is_exp = True
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.phone} — {self.key} ({self.get_by_display()})"
        super().save(*args, **kwargs)
