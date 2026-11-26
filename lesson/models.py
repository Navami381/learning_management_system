from django.db import models
from module.models import Module
from accounts.models import User

# Create your models here.
class Lesson(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField(max_length=200)
    module=models.ForeignKey(Module,on_delete=models.CASCADE,related_name="lessons")
    duration=models.DurationField()
    video_url=models.URLField()
    order = models.PositiveIntegerField(default=0)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)  
    trainer=models.ForeignKey(User,on_delete=models.CASCADE,related_name="lessons")

    def __str__(self):
        return self.title
   