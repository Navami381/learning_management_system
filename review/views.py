from django.shortcuts import render


from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView,ListAPIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from review.models import Review
from review.serializers import ReviewSerializer

from course.models import Course

# Create your views here.
class ReviewCreateView(APIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def post(self,request,pk=None):
        course_id=pk
        course_obj=Course.objects.get(id=course_id)
        form_data=request.data
        serailizer_instance=ReviewSerializer(data=form_data)
        if serailizer_instance.is_valid():
            serailizer_instance.save(student=request.user,course=course_obj)
            return Response(data=serailizer_instance.data)
        else:
            return Response(data=serailizer_instance.errors)

class ReviewList(ListAPIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ReviewSerializer
    queryset=Review.objects.all()

class ReviewRetriveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=ReviewSerializer
    queryset=Review.objects.all()
