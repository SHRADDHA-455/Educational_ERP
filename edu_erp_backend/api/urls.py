# api/urls.py
# Main API router and URL configuration
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    # JWT Authentication Endpoints
    path('v1/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('v1/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Application-specific API Endpoints
    path('v1/accounts/', include('accounts.urls')),
    path('v1/employees/', include('employees.urls')),
    path('v1/attendance/', include('attendance.urls')),
    path('v1/inventory/', include('inventory.urls')),
    path('v1/students/', include('students.urls')),
    path('v1/courses/', include('courses.urls')),
    path('v1/ai/', include('ai_tools.urls')),

    # API Documentation Endpoints
    path('v1/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('v1/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]