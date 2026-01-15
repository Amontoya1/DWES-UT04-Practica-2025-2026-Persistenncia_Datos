from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser): 
    ROLE_CHOICES = [
        ('alumno', 'Alumno'),
        ('profesor', 'Profesor'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='alumno')

    is_student = models.BooleanField(default=True)
    is_teacher = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} ({self.role})"
