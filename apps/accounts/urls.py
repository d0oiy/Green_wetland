from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.StudentRegisterView.as_view(), name='register'),
    path('login/', views.StudentLoginView.as_view(), name='login'),
    path('logout/', views.student_logout_view, name='logout'),
    path('dashboard/', views.student_dashboard_view, name='dashboard'),
    path('profile/', views.student_profile_view, name='profile'),
]
