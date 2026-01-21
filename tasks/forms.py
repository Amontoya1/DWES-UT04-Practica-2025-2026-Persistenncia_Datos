
from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            'title',
            'description',
            'task_type',
            'collaborators',
            'requires_teacher_validation',
            'due_date'
        ]
