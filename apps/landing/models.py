from django.db import models
from apps.core.models import Course, Branch


class Lead(models.Model):

    class Status(models.TextChoices):
        NEW = "new", "Yangi"
        CONTACTED = "contacted", "Bog'lanildi"
        CONVERTED = "converted", "Qabul qilindi"
        REJECTED = "rejected", "Rad etildi"

    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, related_name="leads")
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)
    comment = models.TextField(blank=True)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
    assigned_to = models.ForeignKey(
        "users.User", on_delete=models.SET_NULL, null=True, blank=True, related_name="assigned_leads"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.course}"


class Testimonial(models.Model):

    student_name = models.CharField(max_length=150)
    student_photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)
    text = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} ({self.rating}/5)"


class NewsPost(models.Model):

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    cover_image = models.ImageField(upload_to="news/", blank=True, null=True)
    content = models.TextField()
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
