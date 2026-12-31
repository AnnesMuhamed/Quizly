from rest_framework import serializers

from ..models import Question, Quiz


class QuestionSerializer(serializers.ModelSerializer):
    """Converts a question to JSON."""

    class Meta:
        model = Question
        fields = ['id', 'question_title', 'question_options', 'answer']


class QuizSerializer(serializers.ModelSerializer):
    """Converts a quiz with all its questions to JSON."""

    questions = QuestionSerializer(many=True, read_only=True)

    class Meta:
        model = Quiz
        fields = [
            'id', 'title', 'description', 'created_at',
            'updated_at', 'video_url', 'questions'
        ]
        read_only_fields = ['video_url']


class NewQuestionSerializer(serializers.ModelSerializer):
    """Converts a new question with its dates to JSON."""

    class Meta:
        model = Question
        fields = [
            'id', 'question_title', 'question_options',
            'answer', 'created_at', 'updated_at'
        ]


class NewQuizSerializer(QuizSerializer):
    """Converts a newly created quiz to JSON."""

    questions = NewQuestionSerializer(many=True, read_only=True)
