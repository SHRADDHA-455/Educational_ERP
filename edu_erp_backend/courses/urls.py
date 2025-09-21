# courses/urls.py
# URL routes for courses app
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet

router = DefaultRouter()
router.register(r'list', CourseViewSet)

urlpatterns = router.urls