from django.db import models
from django.utils import timezone
from datetime import datetime, timedelta


class Project(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    owner = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True,blank=True , related_name='owned_project')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Task(models.Model):
    STATUS_CHOICES = [
        ('todo','Нужно сделать'),
        ('in_progress','В процессе'),
        ('done','Выполнено'),
        ('canceled','Отменено'),

    ]

    PRIORITY_CHOICES = [
        ('low','низкий'),
        ('medium','средний'),
        ('high','высокий'),
    ]

    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    @property
    def is_overdue(self):
        if self.due_date:
            return self.due_date <= timezone.now().date() and self.status != 'done'
        return False
    @property
    def is_due_soon(self):
        if self.due_date:
            now=timezone.now().date()
            return now <= self.due_date <= now + timedelta(days=1) and self.status != 'done'
        return False


    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks') # proect
    assignee = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True,blank=True, related_name='tasks') # kto otvetstvenn
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,default='todo') # statys
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES,default='medium' ) #prioritet
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    tags = models.ManyToManyField(Tag, blank=True)

    def __str__(self):
        return f'{self.title} ({self.status})'

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Task
from notifications.services import send_telegram_message

@receiver(post_save, sender=Task)
def task_notification(sender, instance, created, **kwargs):
    if instance.assignee and instance.assignee.telegram_chat_id:
        if created:
            text = f"новая задача- {instance.title}"
        else:
            text= f"изменение задачи- {instance.title} статус {instance.status()}"
        send_telegram_message(instance.assignee.telegram_chat_id, text)
