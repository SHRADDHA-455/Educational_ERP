# core/views.py
# API views for core functionality
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from accounts.models import User
from employees.models import Employee
from students.models import Student
from inventory.models import InventoryItem
from courses.models import Course

class DashboardStatsView(APIView):
    """
    API endpoint to retrieve counts for the dashboard.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        employee_count = Employee.objects.count()
        student_count = Student.objects.count()
        course_count = Course.objects.count()
        inventory_count = InventoryItem.objects.count()

        return Response({
            'employee_count': employee_count,
            'student_count': student_count,
            'course_count': course_count,
            'inventory_count': inventory_count,
        })