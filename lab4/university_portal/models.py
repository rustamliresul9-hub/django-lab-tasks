from django.db import models


class Faculty(models.Model):
    name = models.CharField(max_length=150, unique=True)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.name} ({self.code})"


class Course(models.Model):
    title = models.CharField(max_length=150)
    credits = models.PositiveSmallIntegerField(default=5)

    def __str__(self):
        return f"{self.title} [{self.credits} AKTS]"


class Student(models.Model):
    full_name = models.CharField(max_length=150)
    group_name = models.CharField(max_length=30)
    gpa = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="students",
    )
    courses = models.ManyToManyField(
        Course,
        related_name="students",
        blank=True,
    )

    def __str__(self):
        return f"{self.full_name} ({self.group_name})"