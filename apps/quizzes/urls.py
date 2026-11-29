from django.urls import path
from . import views

app_name = 'quizzes'

urlpatterns = [
    path('', views.quiz_list_view, name='list'),
    path('<slug:slug>/', views.quiz_detail_view, name='detail'),
    path('<slug:slug>/mulai/', views.quiz_take_view, name='take'),
    path('<slug:slug>/submit/', views.quiz_submit_action, name='submit'),
    path('hasil/<int:attempt_id>/', views.quiz_result_view, name='result'),
]
