from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile_create, name='profile_create'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('job_post/', views.job_post, name='job_post'),
    path('job_apply/<int:job_id>/', views.job_apply, name='job_apply'),
]
