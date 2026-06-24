from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('toggle-task/<int:task_id>/', views.toggle_task, name='toggle_task'),
    path('dsa/', views.dsa_page, name='dsa'),
    path('toggle-dsa/<int:problem_id>/', views.toggle_dsa, name='toggle_dsa'),
    path('cloud/', views.cloud_page, name='cloud'),
    path('cloud/<int:topic_id>/', views.update_cloud_topic, name='update_cloud_topic'),
    path('projects/', views.projects_page, name='projects'),
    path('journal/', views.journal_page, name='journal'),
    path('achievements/', views.achievements_page, name='achievements'),
]
