from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView


from accounts.permissions import IsOwner

from course.models import Course


from module.models import Module
from module.serializers import ModuleSerializer

# Create your views here.
class ModuleCreateView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAdminUser]
    def post(self,request,pk=None):

        course_id=pk
        course_object=Course.objects.get(id=course_id)
        form_data=request.data
        serailizer_instance=ModuleSerializer(data=form_data)
        
        if serailizer_instance.is_valid():
            serailizer_instance.save(trainer=request.user,course=course_object)
            return Response(data=serailizer_instance.data)
        else:
            return Response(data=serailizer_instance.errors)

class ModuleRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]
    serializer_class=ModuleSerializer
    queryset=Module.objects.all()
