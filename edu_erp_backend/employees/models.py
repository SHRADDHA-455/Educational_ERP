# employees/models.py
# Models for employees
# employees/models.py
# Models for employees
from django.db import models
from accounts.models import User

class Employee(models.Model):
    """
    Model to represent an employee.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee_profile')
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    position = models.CharField(max_length=255)
    date_joined = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-date_joined']

    def __str__(self):
        return self.name