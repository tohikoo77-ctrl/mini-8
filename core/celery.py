# core/celery.py
import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

app = Celery("mini_8")

# Load config from Django settings
app.config_from_object("django.conf:settings")

# Auto-discover tasks from all installed apps
app.autodiscover_tasks() 

# Optional: Debug
@app.task(ignore_result=True)
def debug_task():
    print("CELERY IS WORKING")
