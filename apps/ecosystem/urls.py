from django.urls import path
from . import views

app_name = 'ecosystem'

urlpatterns = [
    path('', views.lab_index_view, name='lab_index'),
    path('rantai-makanan/', views.food_chain_view, name='food_chain'),
    path('rantai-makanan/<slug:slug>/', views.food_chain_view, name='food_chain_detail'),
    path('jaring-makanan/', views.food_web_view, name='food_web'),
    path('simulasi/', views.simulation_view, name='simulation'),
    path('simulasi/<slug:slug>/', views.simulation_view, name='simulation_detail'),
]
