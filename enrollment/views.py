from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView,ListAPIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from enrollment.models import Enrollment
from enrollment.serializers import EnrollmentSerializer

from course.models import Course



# Create your views here.
class EnrollmentCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    
    def post(self,request,pk=None):

        course_id=pk
        course_object=Course.objects.get(id=course_id)
        form_data=request.data
        serailizer_instance=EnrollmentSerializer(data=form_data)
        
        if serailizer_instance.is_valid():
            serailizer_instance.save(student=request.user,course=course_object)
            return Response(data=serailizer_instance.data)
        else:
            return Response(data=serailizer_instance.errors)

class EnrollmentListView(ListAPIView):
         authentication_classes=[JWTAuthentication]
         permission_classes=[permissions.IsAuthenticated]
         serializer_class=EnrollmentSerializer
         queryset=Enrollment.objects.all()
     
     

class EnrollmentRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=EnrollmentSerializer
    queryset=Enrollment.objects.all()
