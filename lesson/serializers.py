from rest_framework import serializers
from lesson.models import Lesson

class LessonSerializer(serializers.ModelSerializer):
    
    class Meta:
        model=Lesson
        fields="__all__"
        read_only_fields=["id","created_at","updated_at","trainer","module"]
