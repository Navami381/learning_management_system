from django.urls import path
from course.views import CourseListCreateView,CourseRetriveDeleteUpdateView

urlpatterns=[
    path("courses/",CourseListCreateView.as_view()),

    path("courses/<int:pk>/",CourseRetriveDeleteUpdateView.as_view())
]