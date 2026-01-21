
from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),  # Listado de tareas
    path('crear/', views.task_create, name='task_create'),  # Crear tarea
    path('completar/<int:task_id>/', views.complete_task, name='complete_task'),  # Alumno completa
    path('validar/<int:task_id>/', views.validate_task, name='validate_task'),  # Profesor valida
    path('pendientes/', views.pending_validation, name='pending_validation'),  # Tareas a validar
]
