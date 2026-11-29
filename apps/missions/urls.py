from django.urls import path
from . import views

app_name = 'missions'

urlpatterns = [
    path('', views.mission_list_view, name='list'),
    path('<slug:slug>/', views.mission_detail_view, name='detail'),
    path('<slug:slug>/submit/', views.submit_mission_action, name='submit'),
]
