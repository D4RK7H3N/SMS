"""
Vercel serverless entrypoint for SMS-2 Django.
Named vercel_app/ instead of api/ to avoid clashing with the Django app named 'api'.

Vercel Python runtime looks for a module-level `app` WSGI callable.
"""
import os
import sys

# Ensure the repo root is on sys.path so Django can find all apps
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_pos.settings")

from django.core.wsgi import get_wsgi_application

app = get_wsgi_application()
