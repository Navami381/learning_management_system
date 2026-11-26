from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions
from rest_framework.authentication import TokenAuthentication
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView
from accounts.permissions import IsOwner

from module.models import Module
from module.serializers import ModuleSerializer

from lesson.models import Lesson
from lesson.serializers import LessonSerializer

# Create your views here.
class LessonCreateView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAdminUser]
    def post(self,request,pk=None):

        module_id=pk
        module_obj=Module.objects.get(id=module_id)
        form_data=request.data
        serializer_instance=LessonSerializer(data=form_data)
        if serializer_instance.is_valid():
            serializer_instance.save(trainer=request.user,module=module_obj)
            return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)

class LessonRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]
    serializer_class=LessonSerializer
    queryset=Lesson.objects.all()


