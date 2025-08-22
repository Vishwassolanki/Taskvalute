from django.db import models
from django.conf import settings
# Create your models here.


class Category(models.Model):
    name            = models.CharField(max_length=100, unique=True)
    owner           = models.ForeignKey(
                                        settings.AUTH_USER_MODEL,
                                        on_delete=models.CASCADE,
                                        related_name="categories"
                                        )


    def __str__(self):
        return self.name


class Task(models.Model):
    title           = models.CharField(max_length=255,db_index=True)
    description     = models.TextField(blank=True)
    completed       = models.BooleanField(default=False,db_index=True)
    created_at      = models.DateTimeField(auto_now_add=True,db_index=True)
    owner           = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    category        = models.ForeignKey(
                                        Category,
                                        on_delete=models.SET_NULL,
                                        null=True,
                                        blank=True,
                                        related_name="tasks"
                                        )

    def __str__(self):
        return self.title
    

    class Meta:
        indexes = [
            models.Index(fields=['completed']),
            models.Index(fields=['created_at']),
            models.Index(fields=['title']),
        ]


