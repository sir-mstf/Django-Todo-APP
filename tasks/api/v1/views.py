# from rest_framework.response import Response
# from rest_framework.views import APIView
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from rest_framework.permissions import IsAuthenticated
from . import serializers
from tasks.models import Todo


# class TaskListApiView(APIView):
    # def get(self, request):
    #     todos = Todo.objects.filter(owner=request.user)
    #     serializer = serializers.TaskSerializer(todos, many=True)
    #     return Response(serializer.data)


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.TaskSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = {'status': ['exact', 'in']}
    ordering_fields = ['start_date_time']

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Todo.objects.filter(owner=self.request.user)
        else:
            return Todo.objects.none()
