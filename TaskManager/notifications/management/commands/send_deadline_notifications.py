from django.core.management.base import BaseCommand
from django.utils import timezone
from projects.models import Task
from notifications.services import send_telegram_message
from datetime import timedelta

class Command(BaseCommand):
    help = "напоминание о задачах за <24ч"

    def handle(self, *args, **kwargs):
        now = timezone.now().date()
        soon = now + timedelta(hours=24)
        tasks = Task.objects.filter(due_date__lte=soon, due_date__gte=now)
        for task in tasks:
            if task.assignee and task.assignee.telegram_chat_id:
                text=f"напоминание, задача- '{task.title}' дедлайн {task.due_date}"
                send_telegram_message(task.assignee.telegram_chat_id, text)
                self.stdout.write(f"уведомление отправлено- {task.title}")

