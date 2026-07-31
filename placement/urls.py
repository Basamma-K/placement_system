from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('jobs/', views.jobs, name='jobs'),

    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),

    path('login/', views.login_view, name='login'),

    path('register/', views.register_view, name='register'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('success/', views.success, name='success'),

    path('job/<int:id>/', views.job_details, name='job_details'),

]