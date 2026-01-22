from django.urls import path
from . import views

# projects/urls.py
urlpatterns = [
    path('', views.projects, name='projects'),
    path('<uuid:pk>/', views.single_project, name='project'),
    path('create-project/', views.createProject, name='create-project'),
    path('update-project/<uuid:pk>/', views.UpdateProject, name='update-project'),
    path('delete-project/<uuid:pk>/', views.delete_project, name='delete-project'),
]

