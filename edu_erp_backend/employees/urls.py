# employees/urls.py
# URL routes for employees app
from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet

router = DefaultRouter()
router.register(r'list', EmployeeViewSet)

urlpatterns = router.urls