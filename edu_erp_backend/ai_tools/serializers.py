# ai_tools/serializers.py
# Serializers for AI-related data
from rest_framework import serializers

class AttendanceInsightsSerializer(serializers.Serializer):
    """
    Serializer to validate input for attendance insights endpoint.
    """
    start_date = serializers.DateField()
    end_date = serializers.DateField()
    employee_id = serializers.IntegerField(required=False)