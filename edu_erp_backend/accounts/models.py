# accounts/models.py
# Defines the custom user model with roles

from django.db import models
from django.contrib.auth.models import AbstractUser

class Role(models.Model):
    """
    Model to represent user roles (e.g., Student, Employee, Admin).
    """
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('EMPLOYEE', 'Employee'),
        ('STUDENT', 'Student'),
    )
    name = models.CharField(max_length=20, choices=ROLE_CHOICES, unique=True)

    def __str__(self):
        return self.name

class User(AbstractUser):
    """
    Custom User model with a role field.
    """
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.username