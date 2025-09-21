# edu_erp_backend/wsgi.py
# WSGI config for project.
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'edu_erp_backend.settings')

application = get_wsgi_application()