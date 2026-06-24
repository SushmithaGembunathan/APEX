from django.urls import path
from .views import home, add_dsa, add_task, toggle_task

urlpatterns = [
    path('', home, name='home'),
    path('add-dsa/', add_dsa, name='add_dsa'),
    path(
        "add-task/",
        add_task,
        name="add_task"
    ),
    path(
        'toggle-task/<int:task_id>/',
        toggle_task,
        name='toggle_task'
    ),
]