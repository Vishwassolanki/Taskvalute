from django.urls import path,include
# from .views import TaskListCreateView, TaskDetailView
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, CategoryViewSet


router = DefaultRouter()
router.register(r'tasks', TaskViewSet)
router.register(r'categories', CategoryViewSet, basename='category')

# urlpatterns = [
#     # path('', TaskListCreateView.as_view(), name='task-list-create'),
#     # path('<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
#     path('', include(router.urls)),
# ]

urlpatterns = router.urls