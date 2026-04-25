from django.urls import path
from . import views

app_name = 'quiz'

urlpatterns = [
    path('setup/', views.quiz_setup, name='quiz_setup'),
    path('persona/', views.persona_select, name='persona_select'),
    path('pre-quiz/', views.pre_quiz_message, name='pre_quiz_message'),
    path('quiz/', views.quiz_page, name='quiz_page'),
    path('quiz/submit/', views.quiz_result, name='quiz_result'),
    path('result/', views.result, name='result'),
    path('analysis/', views.post_analysis, name='post_analysis'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
]