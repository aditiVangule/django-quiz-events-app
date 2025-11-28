from rest_framework import viewsets, routers, permissions
from .models import *
from .serializers import *

class QuizViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer
    permission_classes = [permissions.AllowAny]

class QuestionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Question.objects.select_related('quiz').all()
    serializer_class = QuestionSerializers
    permission_classes = [permissions.AllowAny]

class AnswerViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Answer.objects.select_related('question').all()
    serializer_class = AnswerSerializers
    permission_classes = [permissions.AllowAny]

class SubmissionViewSet(viewsets.ModelViewSet):
    serializer_class = UserSubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserSubmission.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

router = routers.DefaultRouter()
router.register(r'quizzes', QuizViewSet, basename='quiz')
router.register(r'questions', QuestionViewSet, basename='question')
router.register(r'answers', AnswerViewSet, basename='answer')
router.register(r'submissions', SubmissionViewSet, basename='submission')