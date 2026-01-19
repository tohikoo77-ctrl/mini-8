from django.contrib import admin
from .models import *

# ==========================================
# News
# ==========================================

class NewsImageInline(admin.TabularInline):
    model = NewsImage
    extra = 1
    readonly_fields = ("image_preview",)

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="100" />'
        return "-"
    image_preview.allow_tags = True
    image_preview.short_description = "Preview"


class NewsCommentInline(admin.TabularInline):
    model = NewsComment
    extra = 0
    readonly_fields = ("author", "content", "created_at")
    can_delete = False


@admin.register(New)
class NewAdmin(admin.ModelAdmin):
    list_display = ("title", "new_type", "created_at", "updated_at")
    list_filter = ("new_type", "created_at")
    search_fields = ("title", "description", "short_desc")
    inlines = [NewsImageInline, NewsCommentInline]
    readonly_fields = ("created_at", "updated_at")


@admin.register(NewsType)
class NewsTypeAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Obunachilar)
class ObunachilarAdmin(admin.ModelAdmin):
    list_display = ("email", "subscribed_at")
    readonly_fields = ("subscribed_at",)


# ==========================================
# Category, Brand, Unit
# ==========================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "image")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "logo")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ("name", "short_name")


# ==========================================
# Product
# ==========================================

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    readonly_fields = ("image_preview",)

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="100" />'
        return "-"
    image_preview.allow_tags = True
    image_preview.short_description = "Preview"


class ProductSpecificationInline(admin.TabularInline):
    model = ProductSpecification
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "brand", "unit", "price", "in_stock")
    list_filter = ("category", "brand", "unit", "in_stock")
    search_fields = ("name", "short_description", "full_description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductImageInline, ProductSpecificationInline]


# ==========================================
# Orders
# ==========================================

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "quantity", "price_at_purchase")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("customer__full_name", "customer__phone")
    inlines = [OrderItemInline]


# ==========================================
# Cart
# ==========================================

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("user", "created_at")
    inlines = [CartItemInline]


# ==========================================
# Promotions & PromoCodes
# ==========================================

@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ("name", "promo_type", "discount_value", "is_active", "start_date", "end_date")
    list_filter = ("promo_type", "is_active")
    filter_horizontal = ("products", "categories", "brands")


@admin.register(PromoCode)
class PromoCodeAdmin(admin.ModelAdmin):
    list_display = ("code", "promo_type", "discount_value", "is_active", "start_date", "end_date", "usage_count")
    list_filter = ("promo_type", "is_active")
    search_fields = ("code",)
    filter_horizontal = ("products", "categories", "allowed_users")


@admin.register(PromoCodeUsage)
class PromoCodeUsageAdmin(admin.ModelAdmin):
    list_display = ("promocode", "user", "used_at")
    readonly_fields = ("used_at",)


# ==========================================
# Reviews & Likes
# ==========================================

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("author", "rating", "created_at")
    search_fields = ("author__full_name", "comment")


@admin.register(LikedProduct)
class LikedProductAdmin(admin.ModelAdmin):
    list_display = ("user", "product", "liked_at")
    readonly_fields = ("liked_at",)


# ==========================================
# User addresses
# ==========================================

@admin.register(UserAddress)
class UserAddressAdmin(admin.ModelAdmin):
    list_display = ("user", "title", "region", "city", "is_default")
    list_filter = ("region", "city", "is_default")
    search_fields = ("user__full_name", "title", "street")


# ==========================================
# Users & OTPs
# ==========================================

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("phone", "full_name", "email", "is_staff", "is_active", "date_joined")
    search_fields = ("phone", "full_name", "email")
    list_filter = ("is_staff", "is_active")


@admin.register(Otp)
class OtpAdmin(admin.ModelAdmin):
    list_display = ("user", "key", "by", "is_conf", "is_exp", "created")
    list_filter = ("by", "is_conf", "is_exp", "created")
    search_fields = ("user__phone",)
