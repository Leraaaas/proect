def new_task_message(task):
    return f"новая задача- {task.title}\n срок {task.description}"

def task_update_message(task):
    return f"задача обновлена- {task.title}"

def reminder_message(task):
    return f"напоминаение {task.title}\n срок скоро"