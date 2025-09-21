# ai_tools/views.py
# Views for AI-powered analytics and tools
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.db.models import Count
from django.db.models.functions import TruncDate
import os
import requests

from attendance.models import Attendance
from employees.models import Employee
from .serializers import AttendanceInsightsSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def attendance_insights(request):
    """
    API endpoint for attendance insights.
    Accepts start_date and end_date, and optionally employee_id.
    Returns basic analytics.
    """
    serializer = AttendanceInsightsSerializer(data=request.data)
    if serializer.is_valid():
        start_date = serializer.validated_data['start_date']
        end_date = serializer.validated_data['end_date']
        employee_id = serializer.validated_data.get('employee_id')

        # Base queryset for attendance records
        queryset = Attendance.objects.filter(
            date__range=[start_date, end_date]
        )

        if employee_id:
            queryset = queryset.filter(employee_id=employee_id)

        # Basic analytics: Count of present/absent per day
        daily_stats = queryset.annotate(
            day=TruncDate('date')
        ).values('day').annotate(
            present_count=Count('pk', filter=models.Q(status='Present')),
            absent_count=Count('pk', filter=models.Q(status='Absent'))
        ).order_by('day')
        
        # Example of basic anomaly detection (for demonstration)
        # Find days with a high percentage of absences
        anomalies = []
        for stat in daily_stats:
            total = stat['present_count'] + stat['absent_count']
            if total > 0 and (stat['absent_count'] / total) > 0.5: # More than 50% absent
                anomalies.append({
                    'day': stat['day'],
                    'absent_percentage': (stat['absent_count'] / total) * 100
                })

        data = {
            'daily_stats': list(daily_stats),
            'high_absence_anomalies': anomalies,
            'total_records': queryset.count()
        }

        return Response(data)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def ai_help_endpoint(request):
    """
    A scaffold endpoint to demonstrate how to connect to an LLM.
    Does not use a real API key.
    """
    user_query = request.data.get('query')
    if not user_query:
        return Response({'error': 'Query is required.'}, status=status.HTTP_400_BAD_REQUEST)

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return Response({'message': 'AI integration is not configured. Please set OPENAI_API_KEY.'})

    # This is a placeholder for a real LLM API call.
    # The actual code would use a library like `openai` or `requests`.
    try:
        # Example: Using a placeholder for the API call
        # The following code is commented out to avoid errors without a real API key.
        # response = requests.post(
        #     'https://api.openai.com/v1/completions',
        #     headers={'Authorization': f'Bearer {api_key}'},
        #     json={
        #         "model": "gpt-3.5-turbo",
        #         "prompt": user_query,
        #         "max_tokens": 150
        #     }
        # )
        # response.raise_for_status()
        # llm_response_text = response.json()['choices'][0]['text']
        
        # Placeholder response
        llm_response_text = f"Thank you for your query: '{user_query}'. This is a placeholder response from the AI assistant."

        return Response({'response': llm_response_text})
    except Exception as e:
        return Response({'error': f"Failed to get response from AI: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)