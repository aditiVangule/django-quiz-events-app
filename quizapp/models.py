from django.db import models
from django.conf import settings
# Create your models here.
class Quiz(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
class Question(models.Model):
    QUESTION_TYPES = (
        ('single','Single Choice'),
        ('multiple','Multiple Choice')
    )
    quiz = models.ForeignKey(Quiz, related_name='questions', on_delete=models.CASCADE)
    text = models.TextField()
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES, default='single')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.quiz.title}:{self.text}'
    
class Answer(models.Model):
    question = models.ForeignKey(Question, related_name='answers', on_delete=models.CASCADE)
    text = models.TextField()
    is_correct = models.BooleanField(default=False)
    def __str__(self):
        return self.text

class UserSubmission(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='quiz_submissions'
    )
    username = models.CharField(max_length=100)
    score = models.IntegerField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        if self.user is None:
            return f"{self.username} (guest) - {self.quiz.title}"
        return f"{self.user.username} - {self.quiz.title}"

    
class UserAnswer(models.Model):
    submission = models.ForeignKey(UserSubmission, related_name='user_answers', on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    answer = models.ForeignKey(Answer, null=True, blank=True, on_delete=models.CASCADE)
    is_correct = models.BooleanField(default=False)
    def __str__(self):
        return f'{self.submission.username} - {self.question.id}'

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    location = models.CharField(max_length=200)
    def __str__(self):
        return f'{self.title} - {self.location}'