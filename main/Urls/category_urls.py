from django.urls import path
from main.views.category_list import CategoryListAPIView

urlpatterns = [
    # Kategoriya ro'yxati
    path(
        "categories/",
        CategoryListAPIView.as_view(),
        name="category-list"
    ),
]
