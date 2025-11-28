from rest_framework import serializers
from .models import *

class AnswerSerializers(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['id', 'text', 'is_correct']

class QuestionSerializers(serializers.ModelSerializer):
    answer = AnswerSerializers(many=True, read_only=True)
    class Meta:
        model = Question
        fields = ['id', 'text', 'question_type', 'answer']
    
class QuizSerializer(serializers.ModelSerializer):
    questions = QuestionSerializers(many=True, read_only=True)
    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'questions']

class UserAnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserAnswer
        fields = ['id','question', 'answer', 'is_correct']

class UserSubmissionSerializer(serializers.ModelSerializer):
    user_answers = UserAnswerSerializer(many=True, read_only=True)
    class Meta:
        model = UserSubmission
        fields = ['id', 'quiz', 'username', 'score', 'submitted_at', 'user_answers']
        read_only_fields = ['score', 'submitted_at']