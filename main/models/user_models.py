from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import get_user_model
import datetime

class CustomUserManager(BaseUserManager):
    def create_user(self, username, email, password=None, **extra_fields):
        if not username:
            raise ValueError("Username majburiy")
        if not email:
            raise ValueError("Email majburiy")

        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('SuperUser uchun is_staff=True bolishi kerak.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('SuperUser uchun is_superuser=True bolishi kerak.')

        return self.create_user(username, email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):

    username = models.CharField(max_length=100,unique=True,verbose_name=("Username"))
    email = models.EmailField(unique=True,verbose_name=("Email"))
    first_name = models.CharField( max_length=200, blank=True, null=True, verbose_name=("Full Name"))
    phone = models.CharField( max_length=20, blank=True, null=True, verbose_name=("Telefon raqam"))
    region = models.CharField( max_length=100, blank=True, null=True, verbose_name=_("Hudud"))

    is_staff = models.BooleanField(default=False,)
    is_active = models.BooleanField(default=True,)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = CustomUserManager()

    USERNAME_FIELD = "username"         
    REQUIRED_FIELDS = ["email"]         


    def __str__(self):
        return self.username



User = get_user_model()  


from django.db import models
import datetime  
from django.utils import timezone  


class Otp(models.Model):

    user = models.CharField(max_length=100)
    key = models.CharField(max_length=15)
    tries = models.SmallIntegerField(default=0)
    by = models.CharField(max_length=10, choices=[
        ("login", "Logindan"),
        ("regis", "Registerdan")
    ])
    extra = models.JSONField(default=dict)
    is_exp = models.BooleanField(default=False)
    is_conf = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    
    def check_date(self):
        now = timezone.now()  
        if (now - self.created).total_seconds() >= 3 * 60:
            return False
        return True

    def increment_tries(self):
        self.tries += 1
        if self.tries >= 3:
            self.is_expired = True
        self.save(update_fields=['tries', 'is_expired'])

    def confirm(self):
        self.is_confirmed = True
        self.is_expired = True
        self.save(update_fields=['is_confirmed', 'is_expired'])

    def save(self, *args, **kwargs):
        if self.is_confirmed:
            self.is_expired = True
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} — {self.key} ({self.get_by_display()})"


