from django.db import models
from django.contrib.auth.models import (AbstractBaseUser, PermissionsMixin)

from .managers import UserManager
# Create your models here.

class User(AbstractBaseUser,PermissionsMixin):
    ROLE_CHOICES = (
        ('OWNER', 'Owner'),
        ('MANAGER', 'Manager'),
    )
    name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15, unique=True)
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='OWNER'
    )

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'mobile_number'
    REQUIRED_FIELDS = ['name']

    objects = UserManager()

    def __str__(self):
        return f"{self.name} ({self.mobile_number})"
