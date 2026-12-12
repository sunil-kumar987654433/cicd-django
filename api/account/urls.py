from django.urls import path, include
from rest_framework import routers
from rest_framework.views import APIView
from api.account import views
router = routers.SimpleRouter()

router.register(r"register-user", views.RegisterUserViewSet, basename="register-user")
router.register(r"signin-user", views.SignInUserViewSet, basename="signin-user")


urlpatterns =[
   
]
urlpatterns += router.urls