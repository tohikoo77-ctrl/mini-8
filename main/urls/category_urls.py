from django.urls import path
from main.views.category_list import CategoryListAPIView

urlpatterns = [
    path("categories/",CategoryListAPIView.as_view(),name="category-list" ),
]
