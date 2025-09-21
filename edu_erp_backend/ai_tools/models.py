# ai_tools/models.py
# Models related to AI functionality (e.g., storing AI analysis logs)
# Not strictly necessary for this example, but good practice.
from django.db import models

class AIAnalysisLog(models.Model):
    """
    A model to log AI analysis requests and responses.
    """
    request_timestamp = models.DateTimeField(auto_now_add=True)
    request_data = models.JSONField()
    response_data = models.JSONField(null=True, blank=True)
    success = models.BooleanField(default=False)
    error_message = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"AI Analysis Log at {self.request_timestamp.strftime('%Y-%m-%d %H:%M')}"