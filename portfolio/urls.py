from django.urls import path
from . import views

app_name = 'portfolio'
urlpatterns = [
    path('', views.home, name='home'),
    path('projects/', views.project_list, name='project_list'),
    path('experience/', views.experience, name='experience'),
    path('contact/', views.contact, name='contact'),
]
