from django.contrib import admin
from product.models import Product, ProductImage
# Register your models here.


@admin.register(Product)
class ProductDisplayModel(admin.ModelAdmin):
    list_display =['id', 'name', 'user', 'price']

@admin.register(ProductImage)
class ProductImageDisplayModel(admin.ModelAdmin):
    list_display =['id', 'product', ]