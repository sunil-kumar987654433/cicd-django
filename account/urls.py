from django.urls import path
from account import views

app_name = 'account'
urlpatterns = [
    path("login/", views.LoginViewSet.as_view(), name='login-user'),
    path("user-register/", views.RegisterViewSet.as_view(), name='user-signup'),

    path("Logout/", views.LogOutViewSet.as_view(), name='logout-user'),

    

]