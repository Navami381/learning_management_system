from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,DestroyAPIView,UpdateAPIView,ListAPIView

from accounts.permissions import IsOwner

from task.models import Task
from task.serailizers import TaskSerailizer

from module.models import Module

# Create your views here.
class TaskListCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]


    def post(self,request,pk=None):
        module_id=pk
        module_obj=Module.objects.get(id=module_id)

        form_data=request.data
        serailizer_instance=TaskSerailizer(data=form_data)
        if serailizer_instance.is_valid():
            serailizer_instance.save(trainer=request.user,module=module_obj)
            return Response(data=serailizer_instance.data)
        else:
            return Response(data=serailizer_instance.errors)

class TaskListView(ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    serializer_class=TaskSerailizer
    queryset=Task.objects.all()


class TaskRetriveDeleteUpdateView(RetrieveAPIView,DestroyAPIView,UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    serializer_class=TaskSerailizer
    queryset=Task.objects.all()


