from django.db import models
from accounts.models import User
from course.models import Course

# Create your models here.
class Review(models.Model):
    student=models.ForeignKey(User,on_delete=models.CASCADE,related_name="reviews")
    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name="reviews")
    feedback=models.TextField(max_length=200)
    rating=models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.student} - {self.course}"

