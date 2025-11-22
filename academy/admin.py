from django.contrib import admin
from .models import Trainer, Student, Course

# Register your models here.
class CourseAdmin(admin.ModelAdmin):
    list_display = ['Course_name','Duration']
    list_filter = ['Course_name']


class StudentAdmin(admin.ModelAdmin):
    list_display=['full_name','email','enrolled_course','trainer','is_active']
    list_filter = ['trainer','enrolled_course']
    list_editable = ['trainer','is_active']
    search_fields =['full_name']

class TrainerAdmin(admin.ModelAdmin):
    list_display= ['full_name','email','expertise','Trainer_photo']
    list_filter = ['expertise']
    list_editable = ['expertise']
    search_fields=['full_name']






admin.site.register(Course,CourseAdmin)
admin.site.register(Trainer,TrainerAdmin)
admin.site.register(Student,StudentAdmin)
