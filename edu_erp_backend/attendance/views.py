# attendance/views.py
# API views for attendance models
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Attendance
from .serializers import AttendanceSerializer

class AttendanceViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing attendance records.
    Demonstrates `select_related` for performance.
    """
    queryset = Attendance.objects.all().select_related('student', 'employee')
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]            