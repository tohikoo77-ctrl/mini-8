from django.contrib import admin
from main.models.news_models import New
from main.models.news_models import NewsType
# Register your models here.

@admin.register(New)
class NewAdmin(admin.ModelAdmin):
    pass

@admin.register(NewsType)
class NewsTypeAdmin(admin.ModelAdmin):
    pass
