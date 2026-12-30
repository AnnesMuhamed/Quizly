from django.contrib import admin
from .models import Quiz, Question


class QuizAdmin(admin.ModelAdmin):
    """Shows quizzes with their owner in the admin panel."""

    list_display = ['id', 'title', 'owner', 'created_at']


class QuestionAdmin(admin.ModelAdmin):
    """Shows questions with their related quiz in the admin panel."""

    list_display = ['id', 'question_title', 'quiz']


admin.site.register(Quiz, QuizAdmin)
admin.site.register(Question, QuestionAdmin)
