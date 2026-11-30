from django.db import models
from accounts.models import User
from course.models import Course

# Create your models here.
class Enrollment(models.Model):
    STATUS_CHOICES=[
        ("enrolled","enrolled"),
        ("completed","completed"),
        ("cancelled","cancelled")
    ]
    course=models.ForeignKey(Course,on_delete=models.CASCADE, related_name="enrollments")
    student=models.ForeignKey(User,on_delete=models.CASCADE, related_name="enrollments")
    enrolled_at=models.DateTimeField(auto_now_add=True)
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default="enrolled")

    class Meta:
        unique_together = ('student', 'course')  #Prevents same student enrolling twice in the same course

    def __str__(self):
        return f"{self.student.username} - {self.course.title}"

