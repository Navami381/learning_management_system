from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,DestroyAPIView,UpdateAPIView

from accounts.permissions import IsOwner

from course.models import Course
from course.serializers import CourseSerailizer

# Create your views here.
class CourseListCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    def get(self,request):
        instance=Course.objects.filter(trainer__trainer=request.user)
        serializer_instance=CourseSerailizer(instance,many=True)
        return Response(data=serializer_instance.data)

    def post(self,request):
        form_data=request.data
        serailizer_instance=CourseSerailizer(data=form_data)
        if serailizer_instance.is_valid():
            serailizer_instance.save(trainer=request.user.trainerprofile)
            return Response(data=serailizer_instance.data)
        else:
            return Response(data=serailizer_instance.errors)

class CourseRetriveDeleteUpdateView(RetrieveAPIView,DestroyAPIView,UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    serializer_class=CourseSerailizer
    queryset=Course.objects.all()

