from django.urls import path
from account import views

app_name = 'account'
urlpatterns = [
    path("login/", views.LoginViewSet.as_view(), name='login-user'),
    

]