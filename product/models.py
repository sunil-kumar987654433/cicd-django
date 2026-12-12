import os
from decimal import Decimal
import uuid
from django.db import models
from account.models import CustomUser


class Product(models.Model):
    key = models.UUIDField(unique=True, editable=False, default=uuid.uuid4)
    name = models.CharField(max_length=200)
    user = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name="products")
    price = models.DecimalField(decimal_places=2, max_digits=10, default=Decimal("0.00"))
    discount = models.DecimalField(decimal_places=2, max_digits=10, default=Decimal("0.00"))
    create_at  =  models.DateTimeField(auto_now_add=True)
    updated_at  =  models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"id: {self.id}, product: {self.name}"

def upload_product_list(instance, filename):
    ext = os.path.splitext(filename)[-1].lower()
    print("ext--1---", ext)
    return f"products/{instance.product.user.email}/{instance.key}.{ext}"

class ProductImage(models.Model):
    key = models.UUIDField(unique=True, editable=False, default=uuid.uuid4)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="product_images")
    pic = models.ImageField(upload_to=upload_product_list)




