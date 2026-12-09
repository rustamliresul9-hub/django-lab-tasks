import os
import sys
from pathlib import Path
import django
from django.db.models import Count

BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "university_portal.settings")
django.setup()

from academics.models import Course, Faculty, Student

# 1. filter — GPA 80 və yuxarı olan tələbələr
high_gpa = Student.objects.filter(gpa__gte=80)
print("1. filter (gpa >= 80):", list(high_gpa.values("full_name", "gpa")))

# 2. exclude — 845a6 qrupundan olmayan tələbələr
other_groups = Student.objects.exclude(group_name="845a6")
print("2. exclude (group != 845a6):", list(other_groups.values("full_name", "group_name")))

# 3. order_by — GPA üzrə azalan sıra ilə
ordered_students = Student.objects.order_by("-gpa")
print("3. order_by (-gpa):", list(ordered_students.values("full_name", "gpa")))

# 4. annotate — hər tələbənin götürdüyü fənn sayı
students_with_counts = Student.objects.annotate(course_count=Count("courses"))
print("4. annotate (fənn sayı):")
for s in students_with_counts:
    print(f"  - {s.full_name}: {s.course_count} fənn")

# 5. select_related — tələbə və fakültə məlumatını tək sorğu ilə çəkmək
students_with_faculty = Student.objects.select_related("faculty").all()
print("5. select_related (fakültə):")
for s in students_with_faculty:
    print(f"  - {s.full_name} -> {s.faculty.name}")