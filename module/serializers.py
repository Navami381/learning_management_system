from rest_framework import serializers
from module.models import Module
from lesson.models import Lesson
from lesson.serializers import LessonSerializer

class ModuleSerializer(serializers.ModelSerializer):
    lessons=serializers.SerializerMethodField(read_only=True)
    class Meta:
        model=Module
        fields="__all__"
        read_only_fields=["id","course","created_at","updated_at","trainer","module_number"]

    def get_lessons(self, obj):
        lesson_obj = Lesson.objects.filter(module=obj)
        serializer_instance = LessonSerializer(lesson_obj, many=True)
        return serializer_instance.data