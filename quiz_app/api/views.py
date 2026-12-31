from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from ..models import Quiz
from .permissions import IsQuizOwner
from .serializers import QuizSerializer


class QuizListCreateView(generics.ListAPIView):
    """List all quizzes of the logged in user."""

    serializer_class = QuizSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Quiz.objects.filter(owner=self.request.user)


class QuizDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Shows, updates or delete a single quiz."""

    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer
    permission_classes = [IsAuthenticated, IsQuizOwner]
    http_method_names = ['get', 'patch', 'delete']
