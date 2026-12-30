from django.contrib.auth.models import User
from django.db import models


class Quiz(models.Model):
    """Stores a quiz generated from a Youtube video."""

    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='quizzes'
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    video_url = models.URLField()
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
