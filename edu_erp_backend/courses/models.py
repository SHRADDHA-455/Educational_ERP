# courses/models.py
# Models for courses and student enrollment
from django.db import models
from employees.models import Employee
from students.models import Student

class Course(models.Model):
    """
    Model for a course offered at the institution.
    """
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    teacher = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name

class Enrollment(models.Model):
    """
    Junction model to link students to courses.
    """
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course')
        
    def __str__(self):
        return f"{self.student.name} enrolled in {self.course.name}"