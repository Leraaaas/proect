from django.contrib import admin
from .models import UserNotification

@admin.register(UserNotification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user',
                    'new_task',
                    'task_updated',
                    'reminders')
    list_filter = ('new_task','task_updated','reminders')
    search_fields = ('user__email',)
#list_filter, search_fields - для дальнейшей фильтрации пользователей или уведомлений