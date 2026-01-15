from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('alumno', 'Alumno'),
        ('profesor', 'Profesor'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='alumno'
    )

    @property
    def is_student(self):
        return self.role == 'alumno'

    @property
    def is_teacher(self):
        return self.role == 'profesor'

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
