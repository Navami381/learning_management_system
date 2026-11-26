from django.db import models
from accounts.models import TrainerProfile

# Create your models here.

class Course(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('draft', 'Draft'),
    ]

    title=models.CharField(max_length=100)
    description=models.TextField(max_length=200)
    cover_picture = models.ImageField(upload_to='course_covers/',null=True)
    duration=models.DurationField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    language=models.CharField(max_length=100)
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default="draft")
    trainer=models.ForeignKey(TrainerProfile,on_delete=models.CASCADE,related_name="courses")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title
