from django.shortcuts import render, redirect
from django.utils import timezone

from .forms import DSAForm, DailyTaskForm

from .models import (
    DSAProgress,
    DailyTask,
    Streak,
    Circuit
)

def add_dsa(request):

    if request.method == "POST":
        form = DSAForm(request.POST)

        if form.is_valid():
            form.save()

    else:
        form = DSAForm()

    return render(
        request,
        "dashboard/add_dsa.html",
        {"form":form}
    )
from django.utils import timezone

from django.shortcuts import render
from django.utils import timezone

from .models import (
    DSAProgress,
    DailyTask,
    Streak,
    Circuit
)

def home(request):

    today = timezone.now().date()

    tasks = DailyTask.objects.filter(
        task_date=today
    )

    total_tasks = tasks.count()

    completed_tasks = tasks.filter(
        completed=True
    ).count()

    if total_tasks > 0:

        progress = int(
            (completed_tasks / total_tasks) * 100
        )

    else:

        progress = 0

    streak, created = Streak.objects.get_or_create(
        id=1
    )

    circuit, created = Circuit.objects.get_or_create(
        id=1,
        defaults={
            "name": "Singapore GP",
            "country": "Singapore",
            "progress": 0
        }
    )

    circuit.progress = progress
    circuit.save()

    context = {
        "tasks": tasks,
        "streak": streak,
        "circuit": circuit,
        "progress": progress,
        "completed_tasks": completed_tasks,
        "total_tasks": total_tasks
    }

    return render(
        request,
        'dashboard/home.html',
        context
    )

def toggle_task(request, task_id):

    task = DailyTask.objects.get(id=task_id)

    task.completed = not task.completed

    task.save()

    return redirect('home')

def add_task(request):

    if request.method == "POST":

        form = DailyTaskForm(request.POST)

        if form.is_valid():

            form.save()

    else:

        form = DailyTaskForm()

    return render(
        request,
        "dashboard/add_task.html",
        {"form": form}
    )