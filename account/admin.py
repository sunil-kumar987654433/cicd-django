from django.contrib import admin
from account.models import CustomUser

@admin.register(CustomUser)
class CustomUserModel(admin.ModelAdmin):
    list_display = ['id', 'email', 'is_superuser', 'is_staff']