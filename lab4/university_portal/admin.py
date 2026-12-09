from django.contrib import admin
from .models import Course, Faculty, Student


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "code")
    search_fields = ("name", "code")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "credits")
    search_fields = ("title",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "group_name", "gpa", "faculty")
    list_filter = ("faculty", "group_name")
    search_fields = ("full_name", "group_name")
    filter_horizontal = ("courses",)