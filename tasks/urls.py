from django.urls import path, include
from .views import TaskListView, MakeTaskView, DeleteTaskView, DetailTaskView, UpdateTaskView


app_name = 'tasks'


urlpatterns = [
    path('', TaskListView.as_view(), name='task-list'),
    path('make-task/', MakeTaskView.as_view(), name='make-task'),
    path('task-detail/<int:pk>/', DetailTaskView.as_view(), name='task-detail'),
    path('task-update/<int:pk>/', UpdateTaskView.as_view(), name='task-update'),
    path('delete-task/<int:pk>/', DeleteTaskView.as_view(), name='delete-task'),
    path('api/v1/', include('tasks.api.v1.urls'))
]

