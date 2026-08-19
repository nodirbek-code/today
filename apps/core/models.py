from django.db import models
from django.conf import settings


class Branch(models.Model):
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)

    def __str__(self):
        return self.name


class Course(models.Model):

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.CharField(max_length=300)
    full_description = models.TextField()
    image = models.ImageField(upload_to="courses/", blank=True, null=True)

    duration_months = models.PositiveSmallIntegerField(help_text="Kurs davomiyligi (oy)")
    price = models.DecimalField(max_digits=10, decimal_places=2)

    is_published = models.BooleanField(default=False, help_text="Vizit saytda korinsinmi")
    is_online_available = models.BooleanField(default=True, help_text="LMS orqali onlayn otiladimi")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class TeacherProfile(models.Model):

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="teacher_profile")
    bio = models.TextField()
    experience_years = models.PositiveSmallIntegerField(default=0)
    courses = models.ManyToManyField(Course, related_name="teachers", blank=True)
    photo = models.ImageField(upload_to="teachers/", blank=True, null=True)

    def __str__(self):
        return self.user.get_full_name()
