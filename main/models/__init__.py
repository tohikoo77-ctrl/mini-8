from .user_models import User, CustomUserManager, Otp
from .product_models import (
    ProductImage, Product, Cart, CartItem, Category, Brand,
    ProductSpecification, Promotion, PromoCode, PromoCodeUsage,
    LikedProduct, Review, OrderItem, Order, Unit, UserAddress
)
from .news_models import New, NewsImage, NewsType, NewsComment, Obunachilar
