# ai_tools/urls.py
# URL routes for AI tools
from django.urls import path
from .views import attendance_insights, ai_help_endpoint

urlpatterns = [
    path('attendance_insights/', attendance_insights, name='attendance-insights'),
    path('ai_help/', ai_help_endpoint, name='ai-help'),
]