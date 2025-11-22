from django.shortcuts import render
from django.http import HttpResponse
from academy.models import Course, Trainer, Student
def home(request):
    courses = Course.objects.all().count
    trainer = Trainer.objects.all().count
    student = Student.objects.all().count
    context = {
        'totl_courses' :courses,
        'total_trainer':trainer,
        'total_student':student,
    }

    return render(request, 'home.html',context)