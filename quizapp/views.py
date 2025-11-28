from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from .models import *
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse
from django.contrib.auth import login

# Create your views here.
def home(request):
    quizzes = Quiz.objects.all().order_by('-created_at')[:5]
    events = Event.objects.order_by('date')[:5]
    return render(request, 'home.html', {'quizzes':quizzes, 'events':events})

def quiz_list(request):
    quizzes = Quiz.objects.all().order_by('-created_at')
    return render(request, 'quiz_list.html',{'quizzes':quizzes})

def quiz_attempt(request,quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    questions = quiz.questions.prefetch_related('answers').all()
    if request.method == 'POST':
        raw_name = request.POST.get('user_name','').strip()
        if request.user.is_authenticated:
            name_from_form = request.user.get_username() or raw_name or 'Guest'
            user_obj = request.user
        else:
            name_from_form = raw_name or 'Guest'
            user_obj = None

        # total_questions = questions.count()
        score = 0

        submission = UserSubmission.objects.create(
            quiz = quiz,
            user = user_obj,
            username = name_from_form,
            score = 0,
            submitted_at = timezone.now()
        )

        for question in questions:
            if question.question_type == "multiple":
                field_name = f"question_{question.id}[]"
                selected_ids = request.POST.getlist(field_name)
            else:
                field_name = f"question_{question.id}"
                selected_id = request.POST.get(field_name)
                selected_ids = [selected_id] if selected_id else []

            selected_answers = Answer.objects.filter(
                pk__in=selected_ids,
                question=question,
            )

            correct_ids = set(
                question.answers.filter(is_correct=True).values_list("id", flat=True)
            )
            chosen_ids = set(a.id for a in selected_answers)

            is_correct = bool(chosen_ids) and chosen_ids == correct_ids
            if is_correct:
                score += 1

            # You can still store each chosen answer in UserAnswer:
            for ans in selected_answers:
                UserAnswer.objects.create(
                    submission=submission,
                    question=question,
                    answer=ans,
                    is_correct=ans.is_correct,
                )
            if not selected_answers:
                UserAnswer.objects.create(
                    submission=submission,
                    question=question,
                    answer=None,
                    is_correct=False,
                )
        submission.score = score
        submission.save()

        return redirect('quizapp:quiz_result', submission_id=submission.id)
    
    return render(request, 'quiz_attempt.html',{'quiz':quiz,'questions':questions})

def quiz_result(request, submission_id):
    submission = get_object_or_404(UserSubmission, pk=submission_id)
    total_questions = submission.quiz.questions.count()
    percentage = 0
    if total_questions>0:
        percentage = round((submission.score/total_questions)*100, 2)
        user_answers = submission.user_answers.select_related('question','answer')
    
    return render(request, 'result.html', {'submission':submission, 'total_questions':total_questions, 'percentage':percentage, 'user_answers':user_answers})

def event_list(request):
    events = Event.objects.order_by('date')
    return render(request, 'events.html', {'events':events})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # log the new user in immediately
            login(request, user)
            return redirect(reverse("quizapp:home"))
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})

@login_required
def profile(request):
    return render(request, "registration/profile.html")

@login_required
def quiz_history(request):
    submissions = (UserSubmission.objects.filter(user=request.user).select_related('quiz').order_by('-submitted_at'))
    return render(request, 'history.html', {'submissions':submissions})

@staff_member_required
def quiz_dashboard(request):
    quizzes = Quiz.objects.all().order_by("-created_at")

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "create_quiz":
            title = request.POST.get("title", "").strip()
            description = request.POST.get("description", "").strip()
            if title:
                Quiz.objects.create(title=title, description=description)
                messages.success(request, "Quiz created.")
            else:
                messages.error(request, "Title is required.")

        elif action == "add_question":
            quiz_id = request.POST.get("quiz_id")
            text = request.POST.get("question_text", "").strip()
            qtype = request.POST.get("question_type", "single")
            if quiz_id and text:
                quiz = get_object_or_404(Quiz, pk=quiz_id)
                Question.objects.create(quiz=quiz, text=text, question_type=qtype)
                messages.success(request, "Question added.")
            else:
                messages.error(request, "Quiz, type and question text are required.")

        elif action == "add_answer":
            question_id = request.POST.get("question_id")
            text = request.POST.get("answer_text", "").strip()
            is_correct = request.POST.get("is_correct") == "on"
            if question_id and text:
                question = get_object_or_404(Question, pk=question_id)
                Answer.objects.create(question=question, text=text, is_correct=is_correct)
                messages.success(request, "Answer option added.")
            else:
                messages.error(request, "Question and answer text are required.")

        return redirect("quizapp:quiz_dashboard")

    # include questions and answers for display
    quizzes = quizzes.prefetch_related("questions__answers")
    return render(request, "dashboard.html", {"quizzes": quizzes})