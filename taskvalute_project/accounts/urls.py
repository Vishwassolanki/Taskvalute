from django.urls import include, path
from .views import RegisterView


urlpatterns = [
    # Task-related routes will be added here later
    path('register/', RegisterView.as_view(), name='register'),

]

