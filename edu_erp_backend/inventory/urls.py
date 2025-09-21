# inventory/urls.py
# URL routes for inventory app
from rest_framework.routers import DefaultRouter
from .views import InventoryItemViewSet

router = DefaultRouter()
router.register(r'items', InventoryItemViewSet)

urlpatterns = router.urls