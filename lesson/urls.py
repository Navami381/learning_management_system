from django.urls import path
from lesson.views import LessonCreateView,LessonRetrieveUpdateDeleteView

urlpatterns=[
    path("module/<int:pk>/lessons/",LessonCreateView.as_view()),
    path("lessons/<int:pk>/",LessonRetrieveUpdateDeleteView.as_view())
]
