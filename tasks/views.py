from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Task
from .forms import TaskForm


# 👉 Listado general según rol
@login_required
def task_list(request):
    tasks = Task.objects.filter(created_by=request.user) | Task.objects.filter(collaborators=request.user)
    tasks = tasks.distinct()  # Evita duplicados
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


# 👉 Crear tarea
@login_required
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            form.save_m2m()
            messages.success(request, "Tarea creada correctamente")
            return redirect('task_list')
        else:
            print(form.errors) 
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})


# 👉 Alumno completa tarea
@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.user.role != 'alumno':
        messages.error(request, "Solo los alumnos pueden completar tareas.")
        return redirect('task_list')

    if task.requires_teacher_validation:
        messages.error(request, "Esta tarea requiere validación del profesor.")
        return redirect('task_list')

    task.completed_by_student = True 
    task.save()
    messages.success(request, "Tarea completada por alumno")
    return redirect('task_list')


# 👉 Profesor valida tareas
@login_required
def validate_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == "POST":
        task.validated_by_teacher = True
        task.save()
        messages.success(request, "Tarea validada por profesor")
        return redirect('pending_validation')


# 👉 Tareas pendientes de validación (solo profesores)
@login_required
def pending_validation(request):
    tasks = Task.objects.filter(
        requires_teacher_validation=True,
        completed_by_student=True,
        validated_by_teacher=False
    )
    return render(request, 'tasks/pending_validation.html', {'tasks': tasks})
