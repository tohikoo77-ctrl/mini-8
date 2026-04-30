from import_export import resources
from .models import *

class CategoryResource(resources.ModelResource):
    class Meta:
        model = Category

class BrandResource(resources.ModelResource):
    class Meta:
        model = Brand

class UnitResource(resources.ModelResource):
    class Meta:
        model = Unit

class ProductResource(resources.ModelResource):
    class Meta:
        model = Product

class OrderResource(resources.ModelResource):
    class Meta:
        model = Order

class CartResource(resources.ModelResource):
    class Meta:
        model = Cart

class PromotionResource(resources.ModelResource):
    class Meta:
        model = Promotion

class PromoCodeResource(resources.ModelResource):
    class Meta:
        model = PromoCode

class PromoCodeUsageResource(resources.ModelResource):
    class Meta:
        model = PromoCodeUsage

class ReviewResource(resources.ModelResource):
    class Meta:
        model = Review

class LikedProductResource(resources.ModelResource):
    class Meta:
        model = LikedProduct

class UserAddressResource(resources.ModelResource):
    class Meta:
        model = UserAddress

class UserResource(resources.ModelResource):
    class Meta:
        model = User

class OtpResource(resources.ModelResource):
    class Meta:
        model = Otp

class NewResource(resources.ModelResource):
    class Meta:
        model = New

class NewsTypeResource(resources.ModelResource):
    class Meta:
        model = NewsType

class ObunachilarResource(resources.ModelResource):
    class Meta:
        model = Obunachilar
