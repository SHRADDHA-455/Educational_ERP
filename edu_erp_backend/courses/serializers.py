# courses/serializers.py
# Serializers for course and enrollment models
from employees.models import Employee
from rest_framework import serializers
from .models import Course, Enrollment
from employees.serializers import EmployeeSerializer

class CourseSerializer(serializers.ModelSerializer):
    teacher = EmployeeSerializer(read_only=True) # Read-only for fetching details
    teacher_id = serializers.PrimaryKeyRelatedField(
        queryset=Employee.objects.all(), source='teacher', write_only=True
    )
    
    class Meta:
        model = Course
        fields = ('id', 'name', 'description', 'teacher', 'teacher_id')
        read_only_fields = ('id',)