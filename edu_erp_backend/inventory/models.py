# inventory/models.py
# Models for inventory management
from django.db import models

class InventoryItem(models.Model):
    """
    Model for an item in the school inventory.
    """
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    quantity = models.IntegerField(default=0)
    category = models.CharField(max_length=100, blank=True)
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Inventory Items"

    def __str__(self):
        return self.name