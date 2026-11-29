from django.urls import path
from . import views

app_name = 'learning'

urlpatterns = [
    path('', views.academy_index_view, name='academy_index'),
    path('modul/<slug:slug>/', views.module_detail_view, name='module_detail'),
    path('modul/<slug:module_slug>/pelajaran/<slug:lesson_slug>/', views.lesson_detail_view, name='lesson_detail'),
    path('complete/<int:lesson_id>/', views.complete_lesson_action, name='complete_lesson'),
]
