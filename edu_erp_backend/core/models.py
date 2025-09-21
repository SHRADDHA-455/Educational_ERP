# core/models.py
# Models that are central to the application
from django.db import models

class Setting(models.Model):
    """
    A simple key-value store for application-wide settings.
    """
    key = models.CharField(max_length=255, unique=True)
    value = models.TextField()

    def __str__(self):
        return self.key