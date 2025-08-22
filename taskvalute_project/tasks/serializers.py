from rest_framework import serializers
from .models import Task
from .models import Task, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class TaskSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False
    )
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ['id', 'title', 'description', 'completed', 'category', 'category_id', 'created_at','owner']
    