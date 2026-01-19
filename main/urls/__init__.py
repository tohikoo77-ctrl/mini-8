from .user_update_info import urlpatterns as user_urlpatterns
from .login import urlpatterns as login_urlpatterns
from .news2 import urlpatterns as news2_urlpatterns
from .review import urlpatterns as review_urlpatterns
from .adress_urls import urlpatterns as adress_urlpatterns
from .aksiya_urls import urlpatterns as aksiya_urlpatterns
from .order import urlpatterns as order_urlpatterns
from .product_list import urlpatterns as product_list_urlpatterns
from .product_sravneyia import urlpatterns as product_sravneyia_urlpatterns
from .promotion import urlpatterns as promotion_urlpatterns
from .registr import urlpatterns as registr_urlpatterns
from .updet_password import urlpatterns as updet_password_urlpatterns
from .category_urls import urlpatterns as category_urlpatterns
from .home_urls import urlpatterns as home_urlpatterns
from .likedproduct_crud import urlpatterns as likedproduct_crud_urlpatterns
from .product_detail import urlpatterns as product_detail_urlpatterns

# Barchasini bitta ro'yxatga birlashtiramiz
urlpatterns = (
    user_urlpatterns +
    login_urlpatterns +
    news2_urlpatterns +
    review_urlpatterns +
    adress_urlpatterns +
    aksiya_urlpatterns +
    order_urlpatterns +
    product_list_urlpatterns +
    product_sravneyia_urlpatterns +
    promotion_urlpatterns +
    registr_urlpatterns +
    updet_password_urlpatterns +
    category_urlpatterns +
    home_urlpatterns +
    likedproduct_crud_urlpatterns+
    product_detail_urlpatterns
)

