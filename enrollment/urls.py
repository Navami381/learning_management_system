from django.urls import path
from enrollment.views import EnrollmentCreateView,EnrollmentRetrieveUpdateDeleteView,EnrollmentListView

urlpatterns=[
    path("course/<int:pk>/enroll/",EnrollmentCreateView.as_view()),
    path("enroll/<int:pk>/",EnrollmentRetrieveUpdateDeleteView.as_view()),
    path("enroll/",EnrollmentListView.as_view())
]