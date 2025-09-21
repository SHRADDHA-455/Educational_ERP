# attendance/models.py
# Models for attendance tracking
from django.db import models
from employees.models import Employee
from students.models import Student

class Attendance(models.Model):
    """
    Records attendance for either a student or an employee.
    """
    STATUS_CHOICES = (
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
    )
    # Using GenericForeignKey for a single model to track attendance
    # For simplicity, we use explicit ForeignKey relations here
    student = models.ForeignKey(Student, on_delete=models.SET_NULL, null=True, blank=True)
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    
    class Meta:
        verbose_name_plural = "Attendance"
        # Adds a database index for performance
        indexes = [
            models.Index(fields=['date']),
            models.Index(fields=['student']),
            models.Index(fields=['employee']),
        ]

    def __str__(self):
        if self.student:
            return f"Student {self.student} - {self.status} on {self.date}"
        elif self.employee:
            return f"Employee {self.employee} - {self.status} on {self.date}"
        return f"Unknown - {self.status} on {self.date}"