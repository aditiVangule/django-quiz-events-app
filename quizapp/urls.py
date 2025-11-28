from django.urls import path, include
from . import views
from .api import router as api_router

app_name = 'quizapp'

urlpatterns = [
    path('',views.home, name='home'),
    path('quizzes/', views.quiz_list, name='quiz_list'),
    path('quiz/<int:quiz_id>/', views.quiz_attempt, name='quiz_attempt'),
    path('result/<int:submission_id>/', views.quiz_result, name='quiz_result'),
    path('events/', views.event_list, name='event_list'),
    path('history/', views.quiz_history, name='quiz_history'),
    path("profile/", views.profile, name="profile"),
    path("register/", views.register, name="register"),
    path('dashboard/', views.quiz_dashboard, name='quiz_dashboard'),
    path('api/', include(api_router.urls))
]
