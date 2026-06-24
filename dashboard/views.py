from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CloudTopicStatusForm, DailyTaskForm, DSAForm, JournalForm, ProjectForm
from .models import Achievement, CloudTopic, DailyTask, DSAProgress, JournalEntry, ProjectTracker
from .utils import (
    check_achievements,
    ensure_achievements,
    get_active_circuit,
    get_driver_level,
    get_today,
    seed_cloud_topics,
    update_streaks,
)


def home(request):
    today = get_today()
    task_form = DailyTaskForm(request.POST or None)

    if request.method == 'POST' and task_form.is_valid():
        task = task_form.save(commit=False)
        task.task_date = today
        task.save()
        return redirect('home')

    tasks = DailyTask.objects.filter(task_date=today)
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(completed=True).count()
    progress = int((completed_tasks / total_tasks) * 100) if total_tasks else 0

    streak = update_streaks(today)
    circuit = get_active_circuit()
    check_achievements(streak=streak, circuit=circuit)

    dsa_solved = DSAProgress.objects.filter(completed=True).count()
    cloud_completed = CloudTopic.objects.filter(status='completed').count()
    projects_done = ProjectTracker.objects.filter(status='Completed').count()

    context = {
        'tasks': tasks,
        'task_form': task_form,
        'streak': streak,
        'circuit': circuit,
        'progress': progress,
        'completed_tasks': completed_tasks,
        'total_tasks': total_tasks,
        'driver_level': get_driver_level(streak.overall_streak),
        'dsa_solved': dsa_solved,
        'cloud_completed': cloud_completed,
        'projects_done': projects_done,
        'active_page': 'home',
    }
    return render(request, 'dashboard/home.html', context)


@require_POST
def toggle_task(request, task_id):
    task = get_object_or_404(DailyTask, id=task_id)
    task.completed = not task.completed
    task.save()

    today = get_today()
    streak = update_streaks(today)
    circuit = get_active_circuit()
    check_achievements(streak=streak, circuit=circuit)
    return redirect('home')


def dsa_page(request):
    form = DSAForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        check_achievements()
        return redirect('dsa')

    problems = DSAProgress.objects.all()
    total = problems.count()
    solved = problems.filter(completed=True).count()
    progress_pct = int((solved / total) * 100) if total else 0

    topic_stats = (
        DSAProgress.objects.values('topic')
        .annotate(
            total=Count('id'),
            solved=Count('id', filter=Q(completed=True)),
        )
        .order_by('topic')
    )

    context = {
        'form': form,
        'problems': problems,
        'total': total,
        'solved': solved,
        'progress_pct': progress_pct,
        'topic_stats': topic_stats,
        'active_page': 'dsa',
    }
    return render(request, 'dashboard/dsa.html', context)


@require_POST
def toggle_dsa(request, problem_id):
    problem = get_object_or_404(DSAProgress, id=problem_id)
    problem.completed = not problem.completed
    problem.save()
    check_achievements()
    return redirect('dsa')


def cloud_page(request):
    seed_cloud_topics()
    topics = CloudTopic.objects.all().order_by('category', 'topic_name')

    categories = {}
    for topic in topics:
        categories.setdefault(topic.category, []).append(topic)

    category_stats = {}
    for category, items in categories.items():
        total = len(items)
        completed = sum(1 for item in items if item.status == 'completed')
        in_progress = sum(1 for item in items if item.status == 'in_progress')
        category_stats[category] = {
            'total': total,
            'completed': completed,
            'in_progress': in_progress,
            'pct': int((completed / total) * 100) if total else 0,
        }

    category_data = [
        {
            'name': category,
            'topics': items,
            'stats': category_stats[category],
        }
        for category, items in categories.items()
    ]

    context = {
        'category_data': category_data,
        'active_page': 'cloud',
    }
    return render(request, 'dashboard/cloud.html', context)


def update_cloud_topic(request, topic_id):
    topic = get_object_or_404(CloudTopic, id=topic_id)
    if request.method == 'POST':
        form = CloudTopicStatusForm(request.POST, instance=topic)
        if form.is_valid():
            topic = form.save(commit=False)
            topic.completed = topic.status == 'completed'
            topic.save()
            check_achievements()
    return redirect('cloud')


def projects_page(request):
    form = ProjectForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('projects')

    projects = ProjectTracker.objects.all().order_by('-start_date', 'project_name')

    context = {
        'form': form,
        'projects': projects,
        'active_page': 'projects',
    }
    return render(request, 'dashboard/projects.html', context)


def journal_page(request):
    form = JournalForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('journal')

    entries = JournalEntry.objects.all()

    context = {
        'form': form,
        'entries': entries,
        'active_page': 'journal',
    }
    return render(request, 'dashboard/journal.html', context)


def achievements_page(request):
    ensure_achievements()
    achievements = Achievement.objects.all()
    earned_count = achievements.filter(earned_at__isnull=False).count()

    context = {
        'achievements': achievements,
        'earned_count': earned_count,
        'total_count': achievements.count(),
        'active_page': 'achievements',
    }
    return render(request, 'dashboard/achievements.html', context)
