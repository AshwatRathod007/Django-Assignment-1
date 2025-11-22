from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.Course_page, name='Course'),
    path('trainers/', views.trainer_page, name='trainers'),
    path('students/', views.student_page, name = "student"),
]