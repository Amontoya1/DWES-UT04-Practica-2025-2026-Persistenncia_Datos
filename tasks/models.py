from django.conf import settings
from django.db import models

User = settings.AUTH_USER_MODEL

class Task(models.Model):
    TASK_TYPE = (
        ('individual', 'Individual'),
        ('grupal', 'Grupal'),
        ('evaluable', 'Evaluable'),
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    task_type = models.CharField(max_length=15, choices=TASK_TYPE)

    created_by = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='created_tasks'
    )

    collaborators = models.ManyToManyField(
        User, blank=True, related_name='tasks'
    )

    requires_teacher_validation = models.BooleanField(default=False)

    completed_by_student = models.BooleanField(default=False)
    validated_by_teacher = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField()

    def is_completed(self):
        if self.requires_teacher_validation:
            return self.completed_by_student and self.validated_by_teacher
        return self.completed_by_student

    def __str__(self):
        return self.title
