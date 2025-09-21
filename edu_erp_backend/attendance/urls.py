# attendance/urls.py
# URL routes for the attendance app
from rest_framework.routers import DefaultRouter
from .views import AttendanceViewSet

router = DefaultRouter()
router.register(r'records', AttendanceViewSet)

urlpatterns = router.urls