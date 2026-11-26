from rest_framework import serializers
from course.models import Course
from module.models import Module
from module.serializers import ModuleSerializer
from lesson.models import Lesson
from lesson.serializers import LessonSerializer

class CourseSerailizer(serializers.ModelSerializer):
    modules=serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model=Course
        fields="__all__"
        read_only_fields=["id","created_by","updated_by","trainer"]

    def get_modules(self,obj):
            module_object=Module.objects.filter(course=obj)
            serializer_instance=ModuleSerializer(module_object,many=True)
            return serializer_instance.data

    # def get_lessons(self,obj):
    #      lesson_obj=Lesson.objects.filter(course=obj)
    #      serializer_instance=LessonSerializer(lesson_obj,many=True)
    #      return serializer_instance.data