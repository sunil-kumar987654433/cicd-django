from django import forms
from account.models import CustomUser
from django.contrib.auth.hashers import check_password



class UserLoginForm(forms.Form):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter email",
                "autofocus": True,
            }
        ),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter password",
            }
        ),
    )

    def __init__(self, request= None, *args, **kwargs):   
        self.user_cache = None
        self.request = request
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data =  super().clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        if email and password:
            user = CustomUser.objects.filter(email=email).first()
            if user and check_password(password, user.password):
                self.user_cache = user
            else:
                raise forms.ValidationError("Invalid email or password")
            if not self.user_cache.is_active:
                raise forms.ValidationError("Invalid email or password")
            
        return cleaned_data
    def get_user(self):
        return self.user_cache

        
