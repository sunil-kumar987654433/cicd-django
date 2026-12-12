from django.shortcuts import render
from django.views import View
# Create your views here.
from product.models import Product, ProductImage
from django.db.models import Q, Prefetch
from django.db import connection

class ShowProduct(View):
    def get(self, request):
        products = Product.objects.filter(user=request.user).prefetch_related('product_images')
        context = {'products': products}
        return render(request, template_name="product/saler-product.html", context=context)

class HomeProduct(View):
    def get(self, request, *args, **kwargs):
        active_image = Prefetch(
            'product_images',
            
        )
        user_product = Product.objects.filter(user=request.user).prefetch_related(

        )
        context = {}
        return render(request, template_name="product/home-product.html", context=context)
