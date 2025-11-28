from django.contrib import admin
from .models import *
# Register your models here.
class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 2

class QuestionAdmin(admin.ModelAdmin):
    inlines = [AnswerInline]
    list_display = ('text','quiz','question_type')

admin.site.register(Quiz)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Answer)
admin.site.register(Event)
admin.site.register(UserSubmission)
admin.site.register(UserAnswer)