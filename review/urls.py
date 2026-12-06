from django.urls import path
from review.views import ReviewCreateView,ReviewList,ReviewRetriveUpdateDeleteView

urlpatterns=[
    path("course/<int:pk>/reviews/",ReviewCreateView.as_view()),
    path("reviews/",ReviewList.as_view()),
    path("reviews/<int:pk>/",ReviewRetriveUpdateDeleteView.as_view())

]