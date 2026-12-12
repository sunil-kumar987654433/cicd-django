from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser,  BaseUserManager

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError("Email field required.")
        email = self.normalize_email(email)
        user = self.model(
            email=email,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_staff", True)

        if extra_fields.get("is_superuser") is not True:
            raise ValueError("superuser must have is_superuser=True")
        if extra_fields.get("is_staff") is not True:
            raise ValueError("superuser must have is_staff=True")
        return self.create_user(email, password, **extra_fields)

            
class CustomUser(AbstractUser):
    username = None
    key = models.UUIDField(unique=True, editable=False, default=uuid.uuid4)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(null=True, blank=True, max_length=15)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects  = CustomUserManager()

    def __str__(self):
        return f"<user: {self.id}, <email: {self.email}>"



