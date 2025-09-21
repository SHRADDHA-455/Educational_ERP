# edu_erp_backend/urls.py
# Main URL dispatcher
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('api/v1/core/', include('core.urls')),
]