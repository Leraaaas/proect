from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager, PermissionsMixin

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, full_name=None , **extra_fields):
        if not email:
            raise ValueError('EMAIL бязательно')
        email = self.normalize_email(email)
        user = self.model(email=email,full_name=full_name, **extra_fields)
        user.set_password(password) #хеш
        user.save()
        return user

    def create_superuser(self, email, password,full_name=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

class User(AbstractUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=100)
    telegram_chat_id = models.CharField(max_length=40, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    department = models.ForeignKey('departments.Department',
                                   on_delete=models.SET_NULL,
                                   null=True,
                                   blank=True,
                                   related_name='user')

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name']

    def __str__(self):
        return self.email



