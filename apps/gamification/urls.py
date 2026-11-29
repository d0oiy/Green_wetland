from django.urls import path
from . import views

app_name = 'gamification'

urlpatterns = [
    path('progres-saya/', views.progress_hub_view, name='hub'),
]
