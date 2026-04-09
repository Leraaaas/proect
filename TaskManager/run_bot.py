import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "task_manager.settings")
django.setup()

from notifications.bot import run_bor

run_bor()