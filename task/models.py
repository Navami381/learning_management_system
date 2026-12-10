from django.db import models
from module.models import Module
from accounts.models import User

# Create your models here.
class Task(models.Model):
    title=models.CharField(max_length=100)
    module=models.ForeignKey(Module,on_delete=models.CASCADE)
    trainer=models.ForeignKey(User,on_delete=models.CASCADE)
    description=models.TextField(max_length=200)
    file = models.FileField(upload_to="task_submissions/", blank=True, null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


