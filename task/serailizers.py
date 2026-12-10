from rest_framework import serializers
from task.models import Task

class TaskSerailizer(serializers.ModelSerializer):
    class Meta:
        model=Task
        fields="__all__"
        read_only_fields=["id","trainer","module","created_at","updated_at","file"]