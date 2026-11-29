from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.landing_page_view, name='landing'),
    path('tentang/', views.about_page_view, name='about'),
    path('pencarian/', views.global_search_view, name='search'),
]
