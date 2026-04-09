from django.shortcuts import render
from .models import Task, Project
from users.models import User

from django.utils import timezone
from datetime import timedelta

def task_list(request):
    tasks = Task.objects.all()

    project_id=request.GET.get('project')
    status = request.GET.get('status')
    priority = request.GET.get('priority')
    assignee_id = request.GET.get('assignee')
    search = request.GET.get('search')

    if project_id:
        tasks = tasks.filter(project__id=project_id)
    if status:
        tasks = tasks.filter(status=status)
    if priority:
        tasks = tasks.filter(priority=priority)
    if assignee_id:
        tasks = tasks.filter(assignee__id=assignee_id)
    if search:
        tasks = tasks.filter(title__icontains=search)

    projects = Project.objects.all()
    users = User.objects.all()

    now = timezone.now().date()
    soon = now + timedelta(hours=24)

    # for task in tasks:
    #     if task.due_date:
    #         if task.due_date < now:
    #             task.is_overdue = True
    #             task.due_soon = False
    #         elif task.due_date <= soon:
    #             task.is_overdue = False
    #             task.is_due_soon = True
    #         else:
    #             task.is_overdue = False
    #             task.is_due_soon = False


    context = {'tasks':tasks,
               'projects':projects,
               'users':users}
    return render(request, 'projects/task_list.html', context)

