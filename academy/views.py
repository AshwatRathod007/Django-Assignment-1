from django.shortcuts import render
from .models import Trainer , Student, Course

# Create your views here.
def Course_page(request):
    courses_item = Course.objects.all()
    context = {
        'courses':courses_item
    }
    return render(request,'courses_item.html', context)


def trainer_page(request):
    Trainer_list = Trainer.objects.all()
    context = {
        'tariners' : Trainer_list
    }
    return render(request, 'trainer.html', context)


def student_page(request):
    student_item = Student.objects.all()
    context = {
        'students' : student_item
    }
    return render(request, 'student_page.html', context)
    