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
    list_display = ("username", "phone", "first_name", "email", "is_staff", "is_active", "date_joined")
    search_fields = ("username", "phone", "first_name", "email")
    list_filter = ("is_staff", "is_active")


@admin.register(Otp)
class OtpAdmin(admin.ModelAdmin):
    list_display = ("user", "key", "by", "is_conf", "is_exp", "created")
    list_filter = ("by", "is_conf", "is_exp", "created")
    search_fields = ("user__phone",)
