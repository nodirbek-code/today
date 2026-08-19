from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):


    class Role(models.TextChoices):
        STUDENT = "student", "O'quvchi"
        TEACHER = "teacher", "O'qituvchi"
        MANAGER = "manager", "Menejer (ERP)"
        ADMIN = "admin", "Administrator"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.STUDENT)
    phone = models.CharField(max_length=20, unique=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)


    is_active_student = models.BooleanField(default=True, help_text="tolov qilinmasa student bloklamadi")

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.role})"
