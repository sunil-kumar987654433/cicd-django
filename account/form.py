from django import forms
from account.models import CustomUser
from django.contrib.auth.password_validation import validate_password

class UserRegisterForm(forms.ModelForm):
    confirm_password = forms.CharField(
        label="Confirm Password",
        validators=[validate_password],
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter confirm password",
            }
        ),
    )
    class Meta:
        model = CustomUser
        fields = ("email", 'password', 'confirm_password')

    # def __init__(self, request= None, *args, **kwargs):
    #     self.request = request
    #     self.user_cache = None

    def clean(self):
        cleaned_data =  super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        print(password, confirm_password)

        if password != confirm_password:
            raise forms.ValidationError("both password must be equal")
        # email  =cleaned_data.get("email")
        # self.user_cache = CustomUser.objects.create_user(email=email, password=password)
        # print("ctrea user=--", self.user_cache)
        return cleaned_data
    # def get_user(self):
    #     return self.user_cache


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
        print(password, '========password')
        
        if email and password:
            user = CustomUser.objects.filter(email=email).first()
            print('=check password============',user, user.check_password(password))
            if user and user.check_password(password):
                self.user_cache = user
            else:
                raise forms.ValidationError("Invalid email or password")
            if not self.user_cache.is_active:
                raise forms.ValidationError("Invalid email or password")
            
        return cleaned_data
    def get_user(self):
        return self.user_cache

        
