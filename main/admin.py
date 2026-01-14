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


# ==========================================
# Users & OTPs
# ==========================================

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "phone", "email", "is_staff", "is_active", "date_joined")
    search_fields = ("username", "phone", "email")
    list_filter = ("is_staff", "is_active")


@admin.register(Otp)
class OtpAdmin(admin.ModelAdmin):
    list_display = ("user", "key", "by", "is_conf", "is_exp", "created")
    list_filter = ("by", "is_conf", "is_exp", "created")
    search_fields = ("user__phone",)



from django.contrib import admin
from .models import Product, Category, Brand, Unit, ProductImage, ProductSpecification

# ==========================================
# Category admin
# ==========================================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'created_at')
    prepopulated_fields = {"slug": ("name",)}  # slug avtomatik to‘ldiriladi
    search_fields = ('name',)
    list_filter = ('created_at',)

# ==========================================
# Brand admin
# ==========================================
@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'logo')
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ('name',)

# ==========================================
# Unit admin
# ==========================================
@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'short_name')

# ==========================================
# Product admin
# ==========================================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'brand', 'unit', 'price', 'in_stock', 'quantity', 'created_at')
    list_filter = ('category', 'brand', 'unit', 'in_stock')
    search_fields = ('name', 'category__name', 'brand__name')
    prepopulated_fields = {"slug": ("name",)}

# ==========================================
# Product Images admin
# ==========================================
@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'is_main')
    list_filter = ('is_main',)
    search_fields = ('product__name',)

# ==========================================
# Product Specification admin
# ==========================================
@admin.register(ProductSpecification)
class ProductSpecificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'name', 'value')
    search_fields = ('product__name', 'name')

