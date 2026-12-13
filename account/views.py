from django.shortcuts import render, redirect
from django.views import View
from account.form import UserLoginForm, UserRegisterForm
from django.contrib.auth import login, logout
from account.models import CustomUser
from django.contrib import messages

class RegisterViewSet(View):
    def get(self, request):
        form = UserRegisterForm()
        context = {
            "form": form
        }
        return render(request, template_name="account/userRegister.html", context=context)
    def post(self, request):
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            # user = form.get_user()
            email = form.cleaned_data.get("email")
            password = form.cleaned_data.get("password")
   

            user = CustomUser.objects.create_user(email=email, password=password)
            if user:
                messages.success(request, "Your profile was updated successfully.")
                return redirect("account:login-user")
            else:
                context = {
                    "form": form
                }
                return render(request, template_name="account/userRegister.html", context=context)
        else:
            context = {
                "form": form
            }
            return render(request, template_name="account/userRegister.html", context=context)

class LoginViewSet(View):
    def get(self, request):
        form = UserLoginForm()
        context = {
            "form": form
        }
        return render(request, template_name="account/signin.html", context=context)

    def post(self, request):
        form = UserLoginForm(request, request.POST)
        print(form.is_valid())
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("product:show-saler-product")
        context = {
                    "form": form
                }
        return render(request, template_name="account/signin.html", context=context)

class LogOutViewSet(View):
    def post(self, request):
        logout(request)
        return redirect("account:login-user")