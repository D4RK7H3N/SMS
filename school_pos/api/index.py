"""
Vercel serverless entrypoint for SMS-2 Django.
Lives in api/ for Vercel auto-detection. Does NOT conflict with the Django
api/ app — Vercel uses AST analysis to find `app`, not imports.
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_pos.settings")

from django.core.wsgi import get_wsgi_application

app = get_wsgi_application()
