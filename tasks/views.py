from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from .models import Task
from .forms import TaskForm

User = get_user_model()

@login_required
def task_list(request):
    tasks = Task.objects.filter(created_by=request.user) | request.user.tasks.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

@login_required
def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            form.save_m2m()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})

@login_required
def pending_validation(request):
    if request.user.is_teacher:
        tasks = Task.objects.filter(requires_teacher_validation=True, completed_by_student=True, validated_by_teacher=False)
    else:
        tasks = []
    return render(request, 'tasks/pending_validation.html', {'tasks': tasks})
