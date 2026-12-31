from rest_framework import generics, status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from yt_dlp.utils import DownloadError

from ..models import Quiz
from .permissions import IsQuizOwner
from .serializers import NewQuizSerializer, QuizSerializer
from .utils import build_video_url, generate_quiz, get_video_id


class QuizListCreateView(generics.ListAPIView):
    """List all quizzes of the logged in user."""

    serializer_class = QuizSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Quiz.objects.filter(owner=self.request.user)

    def post(self, request):
        """Creates a new quiz from a YouTube url."""
        video_id = get_video_id(str(request.data.get('url')))
        if video_id is None:
            raise ValidationError({'detail': 'Invalid YouTube url.'})
        try:
            quiz = generate_quiz(request.user, build_video_url(video_id))
        except DownloadError:
            raise ValidationError({'detail': 'Video not available.'})
        serializer = NewQuizSerializer(quiz)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class QuizDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Shows, updates or delete a single quiz."""

    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer
    permission_classes = [IsAuthenticated, IsQuizOwner]
    http_method_names = ['get', 'patch', 'delete']
