from datetime import datetime

from django.db import models
from django.utils.text import slugify
from .user_models import User
from django.utils import timezone
import datetime

# ==========================================
# Kategoriya modeli 
# =========================================


class Category(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to="categories/", blank=True, null=True)
    slug = models.SlugField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


# ==========================================
# Brend modeli 
# ==========================================


class Brand(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    logo = models.ImageField(upload_to="brands/", blank=True, null=True)

    def __str__(self):
        return self.name


# ==========================================
# O‘lchov birligi
# ==========================================


class Unit(models.Model):
    name = models.CharField(max_length=100)
    short_name = models.CharField(max_length=20)

    def __str__(self):
        return self.short_name


# ==========================================
# Product modeli
# ==========================================


class Product(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True, blank=True)
    unit = models.ForeignKey(Unit, on_delete=models.SET_NULL, null=True, blank=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)
    in_stock = models.BooleanField(default=True)
    quantity = models.FloatField(default=0)  

    short_description = models.TextField(blank=True)
    full_description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="products/")
    is_main = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.product.name} image"


class ProductSpecification(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="specifications")
    name = models.CharField(max_length=200)
    value = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name}: {self.value}"


# ==========================================
# Order modeli
# ==========================================


class Order(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    created_at = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = [
        ("new", "Yangi"),
        ("processing", "Ko‘rib chiqilmoqda"),
        ("done", "Tugallangan"),
        ("canceled", "Bekor qilingan"),
    ]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")

    def __str__(self):
        return f"Buyurtma #{self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)

    quantity = models.FloatField()
    price_at_purchase = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        if not self.price_at_purchase:
            self.price_at_purchase = self.product.price
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product} × {self.quantity}"


# ==========================================
# Savat modeli
# ==========================================


class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="cart")
    created_at = models.DateTimeField(auto_now_add=True)

    def total_price(self):
        return sum(item.total_price() for item in self.items.all())

    def __str__(self):
        return f"Cart of {self.user.full_name or self.user.phone}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.FloatField(default=1)

    def total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


# ==========================================
# Aksiya (Promotion) modeli
# ==========================================


class Promotion(models.Model):
    PROMO_TYPE_CHOICES = [
        ("percent", "Foizli chegirma (процентная)"),
        ("fixed", "Fiks chegirma (сумма)"),
    ]

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    promo_type = models.CharField(max_length=20, choices=PROMO_TYPE_CHOICES)
    discount_value = models.FloatField()  

    products = models.ManyToManyField(Product, blank=True, related_name="promotions")
    categories = models.ManyToManyField(Category, blank=True, related_name="promotions")
    brands = models.ManyToManyField(Brand, blank=True, related_name="promotions")

    start_date = models.DateTimeField(default=timezone.now)
    end_date = models.DateTimeField(blank=True, null=True)

    banner = models.ImageField(upload_to="promotions/", blank=True, null=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def is_valid(self):
        now = timezone.now()
        if not self.is_active:
            return False
        if self.start_date and self.start_date > now:
            return False
        if self.end_date and self.end_date < now:
            return False
        return True

    def apply_discount(self, original_price):
        if self.promo_type == "percent":
            return original_price * (1 - self.discount_value / 100)
        elif self.promo_type == "fixed":
            return max(original_price - self.discount_value, 0)
        return original_price


# ==========================================
# PromoCode modeli  
# ==========================================


class PromoCode(models.Model):
    PROMO_TYPE_CHOICES = [
        ("percent", "Foizli chegirma"),
        ("fixed", "Fiks summaga chegirma"),
        ("free_delivery", "Bepul yetkazib berish"),
    ]

    code = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    promo_type = models.CharField(max_length=20, choices=PROMO_TYPE_CHOICES)
    discount_value = models.FloatField(blank=True, null=True)  # foiz yoki summa

    products = models.ManyToManyField("Product", blank=True, related_name="promocodes")
    categories = models.ManyToManyField("Category", blank=True, related_name="promocodes")

    # Qaysi userlarga ruxsat berilgan 
    allowed_users = models.ManyToManyField(User, blank=True, related_name="allowed_promocodes")

    min_order_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    max_usage = models.PositiveIntegerField(default=0)  # 0 = cheksiz
    usage_count = models.PositiveIntegerField(default=0)
    max_usage_per_user = models.PositiveIntegerField(default=0)  # 0 = cheksiz


    start_date = models.DateTimeField(default=timezone.now)
    end_date = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code


    # --- Promo kod tekshirish ---
    def is_valid(self, user=None):
        now = timezone.now()

        if not self.is_active:
            return False

        if self.start_date and self.start_date > now:
            return False

        if self.end_date and self.end_date < now:
            return False

        if self.max_usage > 0 and self.usage_count >= self.max_usage:
            return False

        if user:
            if self.allowed_users.exists() and user not in self.allowed_users.all():
                return False

            if self.max_usage_per_user > 0:
                used_by_user = PromoCodeUsage.objects.filter(
                    user=user, promocode=self
                ).count()

                if used_by_user >= self.max_usage_per_user:
                    return False

        return True

    # --- Promoni qo‘llash ---
    def apply_discount(self, amount):
        """
        amount = umumiy summa (cart yoki order summasi)
        """
        if self.promo_type == "percent":
            return amount * (1 - self.discount_value / 100)

        elif self.promo_type == "fixed":
            return max(amount - self.discount_value, 0)

        elif self.promo_type == "free_delivery":
            return amount  # narx o‘zgarmaydi, ammo tashqi logika delivery=0 qiladi

        return amount
    

class PromoCodeUsage(models.Model):
    promocode = models.ForeignKey(PromoCode, on_delete=models.CASCADE, related_name="usages")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="promocode_usages")
    used_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.full_name or self.user.phone} used {self.promocode.code} at {self.used_at}"


# ==========================================
# Otzivlar moвeli  
# ==========================================

class Review(models.Model):

    BAHOLAR = [
        ("1", "Ota yomon"),
        ("2", "Yomon"),
        ("3", "Ortacha"),
        ("4", "Yaxshi"),
        ("5", "A'lo"),
    ]    
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="product_reviews")
    rating = models.CharField(max_length=1,choices=BAHOLAR)  # 1 dan 5 gacha
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.author.full_name or self.author.phone or self.author.full_name} for {self.product.name}"

# ===========================================
# liked products modeli  
# ============================================

class LikedProduct(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="liked_products")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="liked_by")
    liked_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return f"{self.user.full_name or self.user.phone} likes {self.product.name}"
    

# ===========================================
# User adress modeli  
# ============================================


class UserAddress(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="addresses")
    title = models.CharField(max_length=100,help_text="Masalan: Uy, Ishxona")
    region = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=255)
    house = models.CharField(max_length=50, blank=True, null=True)
    apartment = models.CharField(max_length=50, blank=True, null=True)

    comment = models.TextField(blank=True, null=True)

    is_default = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.is_default:
            UserAddress.objects.filter(user=self.user,is_default=True).update(is_default=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.phone or self.user.full_name} — {self.title}"
