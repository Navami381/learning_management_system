from django.db import models
from course.models import Course
from accounts.models import User

# Create your models here.
class Module(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField(max_length=200)
    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name="module")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    module_number=models.PositiveIntegerField(default=0)
    trainer=models.ForeignKey(User,on_delete=models.CASCADE,related_name="modules")
    

    def __str__(self):
        return self.title


    def save(self,*args,**kwargs):
        if not self.pk:
            last_module_object = Module.objects.filter(course=self.course).order_by("module_number").last()

            if last_module_object:
                self.module_number = last_module_object.module_number + 1
            else:
                self.module_number = 1

        return super().save(*args,**kwargs)