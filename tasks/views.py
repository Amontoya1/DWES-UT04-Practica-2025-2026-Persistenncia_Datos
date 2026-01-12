from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Task
from .forms import TaskForm

@login_required
def task_list(request):
    if request.user.role == 'profesor':
        tasks = Task.objects.filter(created_by=request.user)
    else:
        tasks = Task.objects.filter(assigned_to=request.user)
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


@login_required
def task_create(request):
    if request.user.role != 'profesor':
        messages.error(request, "Solo el profesor puede crear tareas.")
        return redirect('task_list')

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            form.save_m2m()
            messages.success(request, "Tarea creada correctamente.")
            return redirect('task_list')
    else:
        form = TaskForm()

    return render(request, 'tasks/task_form.html', {'form': form})


@login_required
def task_complete(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if task.task_type == 'evaluative' and request.user.role != 'profesor':
        messages.error(request, "Solo el profesor puede marcar evaluables como completadas.")
        return redirect('task_list')

    task.completed = True
    task.save()
    messages.success(request, "Tarea marcada como completada.")
    return redirect('task_list')
