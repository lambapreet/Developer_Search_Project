from django.urls import path
from . import views

urlpatterns = [
    path('', views.profile, name='profiles'),
    path('<uuid:pk>/', views.user_profile, name='user-profile'),  # Fixed: removed leading slash
    path('login/', views.loginPage, name='login'),
    path('logout/', views.logoutUser, name='logout'),
    path('register/', views.registerUser, name='register'),
    path('account/', views.user_account, name='account'),
    path('edit-account/', views.edit_account, name='edit-account'),
    path('create-skill/', views.create_skill, name='create-skill'),
    path('update-skill/<str:pk>/', views.update_skill, name='update-skill'),
    path('delete_skill/<str:pk>/', views.delete_skill, name='delete-skill'),
    
    path('inbox/', views.inbox, name='inbox'),
    path('message/<str:pk>/', views.messageView, name='message'),
    path('create-message/<str:pk>/', views.create_message, name='create-message'),
]
