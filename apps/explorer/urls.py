from django.urls import path
from . import views

app_name = 'explorer'

urlpatterns = [
    path('', views.explorer_index_view, name='index'),
    path('spesies/<slug:slug>/', views.organism_detail_view, name='organism_detail'),
    path('habitat/<slug:slug>/', views.habitat_detail_view, name='habitat_detail'),
]
