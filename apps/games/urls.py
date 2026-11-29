from django.urls import path
from . import views

app_name = 'games'

urlpatterns = [
    path('', views.games_index_view, name='index'),
    path('main/<slug:slug>/', views.game_play_view, name='play'),
    path('api/submit/<slug:slug>/', views.submit_game_score_api, name='submit_score'),
]
