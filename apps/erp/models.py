from django.db import models
from django.conf import settings
from apps.core.models import Course, Branch


class Group(models.Model):

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="groups")
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="groups")
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="teaching_groups")
    name = models.CharField(max_length=100, help_text="python u 15")
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    schedule = models.CharField(max_length=100, help_text="'Dush/Chor/Juma 18:00'")
    room = models.CharField(max_length=50, blank=True)
    max_students = models.PositiveSmallIntegerField(default=15)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class GroupStudent(models.Model):

    class Status(models.TextChoices):
        ACTIVE = "active", "Faol"
        GRADUATED = "graduated", "Tugatgan"
        LEFT = "left", "Chetlatilgan"
        FROZEN = "frozen", "Muzlatilgan"

    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="students")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="group_memberships")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    joined_at = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ("group", "student")


class Payment(models.Model):

    class Method(models.TextChoices):
        CASH = "cash", "Naqd"
        CARD = "card", "Karta orqali"
        TRANSFER = "transfer", "Onlayn tolov"

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="payments")
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, related_name="payments")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=20, choices=Method.choices, default=Method.CASH)
    for_month = models.DateField(help_text="Qaysi oy uchun tolov ")
    received_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="received_payments"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.amount} ({self.for_month})"


class Attendance(models.Model):

    class Status(models.TextChoices):
        PRESENT = "present", "Keldi"
        ABSENT = "absent", "Kelmadi"
        LATE = "late", "Kechikdi"
        EXCUSED = "excused", "Sababli"

    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="attendances")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="attendances")
    date = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PRESENT)
    marked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="marked_attendances"
    )

    class Meta:
        unique_together = ("group", "student", "date")


class Employee(models.Model):

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="employee_profile")
    position = models.CharField(max_length=100, help_text="masalan 'backend oqituvchisi' ")
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, related_name="employees")
    salary_base = models.DecimalField(max_digits=10, decimal_places=2)
    hire_date = models.DateField()

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.position}"


class Payroll(models.Model):

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="payrolls")
    month = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)
    paid_at = models.DateTimeField(blank=True, null=True)
