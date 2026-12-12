from django.urls import path
from rest_framework import routers
from api.product import views

router = routers.SimpleRouter()

router.register("product", views.ProductViewSet, basename='product')
urlpatterns =[


]+router.urls