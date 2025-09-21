# students/models.py
# Models for students
from django.db import models
from accounts.models import User

class Student(models.Model):
    """
    Model to represent a student.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()
    enrollment_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name