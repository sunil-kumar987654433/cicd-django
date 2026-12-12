from django.urls import path
from product import views
app_name = 'product'

urlpatterns = [
    path('show-saler-product/', views.ShowProduct.as_view(), name='show-saler-product'),
    path('home/', views.HomeProduct.as_view(), name='home-product'),

]