# students/urls.py
# URL routes for students app
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet

router = DefaultRouter()
router.register(r'list', StudentViewSet)

urlpatterns = router.urls