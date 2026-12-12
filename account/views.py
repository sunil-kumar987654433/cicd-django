from django.shortcuts import render, redirect
from django.views import View
from account.form import UserLoginForm
from django.contrib.auth import login
from account.models import CustomUser

class LoginViewSet(View):
    def get(self, request):
        form = UserLoginForm()
        context = {
            "form": form
        }
        return render(request, template_name="account/signin.html", context=context)

    def post(self, request):
        print("==============", request.POST)
        form = UserLoginForm(request, request.POST)
        # print("form--", form)
        print(form.is_valid())
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("product:show-saler-product")
        context = {
                    "form": form
                }
        return render(request, template_name="account/signin.html", context=context)
        