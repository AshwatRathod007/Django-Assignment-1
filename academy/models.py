from django.db import models

# Create your models here.
class Course(models.Model):
    Course_name = models.CharField(max_length=100)
    Description = models.TextField()
    Duration = models.IntegerField()
    Course_image = models.ImageField(blank=True, null=True)

    def __str__(self):
        return f'{self.Course_name}'
    
class Trainer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    expertise = models.ForeignKey(Course, on_delete=models.SET_NULL, blank=True, null=True)
    Trainer_photo = models.ImageField(blank=True, null=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    
    def full_name(self):
        return f'{self.first_name} {self.last_name}'
    
class  Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    enrolled_course = models.ForeignKey(Course, on_delete=models.SET_NULL, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    trainer = models.ForeignKey(Trainer, on_delete=models.SET_NULL, blank=True,  null=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

