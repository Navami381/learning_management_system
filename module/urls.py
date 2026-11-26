from django.urls import path
from module.views import ModuleCreateView,ModuleRetrieveUpdateDeleteView

urlpatterns=[
    path("course/<int:pk>/modules/",ModuleCreateView.as_view()),
    path("modules/<int:pk>/",ModuleRetrieveUpdateDeleteView.as_view())

]