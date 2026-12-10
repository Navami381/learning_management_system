from django.urls import path
from task.views import TaskListCreateView,TaskRetriveDeleteUpdateView,TaskListView

urlpatterns=[
    path("module/<int:pk>/tasks/",TaskListCreateView.as_view()),
    path("tasks/",TaskListView.as_view()),
    path("tasks/<int:pk>/",TaskRetriveDeleteUpdateView.as_view())
    
]