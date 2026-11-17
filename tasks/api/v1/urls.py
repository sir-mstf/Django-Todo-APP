from django.urls import path
from rest_framework import routers
from . import views


app_name = 'api-v1'


router = routers.DefaultRouter()
router.register('todo', viewset=views.TaskViewSet, basename='todos')

urlpatterns = [
    # path('todos', views.TaskListApiView.as_view({'get': 'get'}), name='task-detail'),
    # path('/todos', views.TaskViewSet.as_view(), name='todos'),
] + router.urls