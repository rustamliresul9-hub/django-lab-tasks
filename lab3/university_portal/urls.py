from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('db-test/', views.db_lab_view, name='db_lab_view'),
]