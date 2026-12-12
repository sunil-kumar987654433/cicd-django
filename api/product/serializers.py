from rest_framework import serializers
from product.models import ProductImage, Product
from account.models import CustomUser
from decimal import Decimal

class ProductImageSerializers(serializers.ModelSerializer):
    # product = serializers.IntegerField(source='product.id')
    class Meta:
        model = ProductImage
        fields = ('product', 'pic')

class ProductSerializers(serializers.ModelSerializer):
    user = serializers.HiddenField(default= serializers.CurrentUserDefault() )
    price = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=0,default=Decimal("0.00"))
    discount = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=0, default=Decimal("0.00"))

    uploaded_image = serializers.ListField(
        required=True,
        write_only=True,
        child=serializers.ImageField(use_url=False, allow_empty_file=False)
    )
    product_images = ProductImageSerializers(many=True, read_only=True)
    
    class Meta:
        model = Product
        fields = ("name", 'user', 'price', 'discount','product_images', 'uploaded_image')

    # def to_internal_value(self, data):
    #     d= super().to_internal_value(data)
    #     p=d.copy()
    #     print(p.keys())
    #     return p

    def create(self, validated_data):
        uploaded_image = validated_data.pop('uploaded_image')
        product = Product.objects.create(**validated_data)

        ProductImage.objects.bulk_create([
            ProductImage(product=product, pic=image) for image in uploaded_image
        ])
        return product