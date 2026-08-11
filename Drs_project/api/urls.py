from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path("api/students/", views.student_api),
    
    path("api/students/<int:pk>", views.studentDetailView),
]