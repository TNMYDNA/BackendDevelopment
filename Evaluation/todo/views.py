from django.shortcuts import get_object_or_404, redirect, render
from .models import Task


def task_list(request):
    """Display all tasks ordered by newest first."""
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'todo/task_list.html', {'tasks': tasks})


def add_task(request):
    """Create a new task."""
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            Task.objects.create(title=title)
        return redirect('task_list')

    return render(request, 'todo/add_task.html')


def edit_task(request, task_id):
    """Update an existing task's title."""
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            task.title = title
            task.save()
        return redirect('task_list')

    return render(request, 'todo/edit_task.html', {'task': task})


def toggle_task(request, task_id):
    """Toggle a task's completion status."""
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')


def delete_task(request, task_id):
    """Delete an existing task."""
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task_list')
