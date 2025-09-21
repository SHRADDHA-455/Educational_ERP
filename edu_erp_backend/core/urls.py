# core/urls.py
# URL routes for core functionality (e.g., dashboard stats)
from django.urls import path
from .views import DashboardStatsView

urlpatterns = [
    path('dashboard_stats/', DashboardStatsView.as_view(), name='dashboard-stats'),
]