from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('create_user',CreateUserAPIVIew.as_view()),
    path('get_all_data/',CreateUserAPIVIew.as_view()),
    path('get_data/<int:id>',CreateUserAPIVIew.as_view()),
    path('get_all_task',UserTaskCreation.as_view()),
    path('get_task/<int:id>',UserTaskCreation.as_view()), 
    path('delete_task/<int:id>',UserTaskCreation.as_view()), 
    path('delete_all_data',CreateUserAPIVIew.as_view()),
    path('delete_data/<int:id>',CreateUserAPIVIew.as_view()),
    path('mark_status',MarkTaskStatusAPIView.as_view()),
    path('get_task_status/<str:task_status>',MarkTaskStatusAPIView.as_view())
]