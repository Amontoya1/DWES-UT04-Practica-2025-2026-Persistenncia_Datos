from django.urls import path
from .views import task_list, create_task, pending_validation

urlpatterns = [
    path('', task_list, name='task_list'),
    path('new/', create_task, name='create_task'),
    path('validate/', pending_validation, name='pending_validation'),
]
