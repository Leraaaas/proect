from django.contrib import admin
from .models import Project, Task, Tag

@admin.register(Project)
class Project(admin.ModelAdmin):
    list_display = ('name', 'owner','created_at')
    search_fields = ('name','owner__email')

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title',
                    'project',
                    'assignee',
                    'status',
                    'priority',
                    'due_date',
                    'created_at',)
    list_filter = ('status','priority','project')
    search_fields = ('title','assignee__email','project__name')


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
