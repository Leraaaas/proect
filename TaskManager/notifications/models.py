from django.db import models
from users.models import User

class UserNotification(models.Model):
    user = models.OneToOneField('users.User', on_delete=models.CASCADE, related_name='уведомления')
    new_task = models.BooleanField(default=True)
    task_updated = models.BooleanField(default=True)
    reminders = models.BooleanField(default=True)

    def __str__(self):
        return f'уведомление для {self.user.email}'

