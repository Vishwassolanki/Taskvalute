from django.shortcuts import render

# Create your views here.


from rest_framework import generics, permissions
from rest_framework import viewsets
from .models import Task
from .models import Task, Category
from .serializers import TaskSerializer, CategorySerializer
from .permissions import IsOwnerOrAdmin
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


# class TaskListCreateView(generics.ListCreateAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
#     permission_classes = [permissions.IsAuthenticated]

#     def perform_create(self, serializer):
#         # This will associate the task with the current logged-in user
#         serializer.save(user=self.request.user)


# class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
#     permission_classes = [permissions.IsAuthenticated]


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['completed']  # filter by ?completed=true
    search_fields = ['title', 'description']  # search by ?search=keyword
    ordering_fields = ['created_at']  # order by ?ordering=created_at or -created_at

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
        permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdmin]


    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)


class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)