from datetime import timedelta

from django.utils import timezone

from .models import Achievement, Circuit, CloudTopic, DailyTask, Streak

CIRCUIT_ROTATION_DAYS = 14

ACHIEVEMENT_DEFINITIONS = [
    {'slug': 'first-task', 'name': 'First Task', 'icon': '🏅', 'description': 'Complete your first daily task'},
    {'slug': 'first-dsa', 'name': 'First DSA Problem', 'icon': '🏅', 'description': 'Solve your first DSA problem'},
    {'slug': 'first-aws', 'name': 'First AWS Topic', 'icon': '🏅', 'description': 'Complete your first AWS topic'},
    {'slug': '7-day-streak', 'name': '7 Day Streak', 'icon': '🏅', 'description': 'Reach a 7-day overall streak'},
    {'slug': '30-day-streak', 'name': '30 Day Streak', 'icon': '🏅', 'description': 'Reach a 30-day overall streak'},
    {'slug': 'singapore-champion', 'name': 'Singapore GP Champion', 'icon': '🏅', 'description': 'Finish Singapore GP with 100% progress'},
]

CLOUD_TOPICS = {
    'Linux': ['Commands', 'File Permissions', 'Processes', 'Bash'],
    'Networking': ['OSI', 'TCP/IP', 'DNS', 'HTTP', 'HTTPS', 'Routing', 'Subnetting'],
    'AWS': ['IAM', 'EC2', 'S3', 'VPC', 'Route53', 'RDS', 'Lambda', 'CloudWatch'],
}

DRIVER_LEVELS = [
    (0, 'Rookie'),
    (3, 'Novice'),
    (7, 'Pro Driver'),
    (14, 'Expert'),
    (30, 'Champion'),
    (60, 'Legend'),
]


def get_today():
    return timezone.now().date()


def ensure_achievements():
    for definition in ACHIEVEMENT_DEFINITIONS:
        Achievement.objects.get_or_create(
            slug=definition['slug'],
            defaults={
                'name': definition['name'],
                'icon': definition['icon'],
                'description': definition['description'],
            },
        )


def award_achievement(slug):
    ensure_achievements()
    achievement = Achievement.objects.filter(slug=slug, earned_at__isnull=True).first()
    if achievement:
        achievement.earned_at = timezone.now()
        achievement.save(update_fields=['earned_at'])
    return achievement


def get_driver_level(overall_streak):
    level = 'Rookie'
    for threshold, title in DRIVER_LEVELS:
        if overall_streak >= threshold:
            level = title
    return level


def category_tasks_complete(today, category):
    tasks = DailyTask.objects.filter(task_date=today, category=category)
    if not tasks.exists():
        return False
    return not tasks.filter(completed=False).exists()


def reset_stale_streaks(streak, today):
    """Reset streak counters when a day was missed (no completion on the prior day)."""
    yesterday = today - timedelta(days=1)

    category_fields = [
        ('dsa_streak', 'dsa_last_date'),
        ('cloud_streak', 'cloud_last_date'),
        ('project_streak', 'project_last_date'),
    ]

    for streak_field, date_field in category_fields:
        last_date = getattr(streak, date_field)
        if last_date and last_date < yesterday:
            setattr(streak, streak_field, 0)

    if streak.overall_last_date and streak.overall_last_date < yesterday:
        streak.overall_streak = 0


def _update_category_streak(streak, category, today):
    field_map = {
        'DSA': ('dsa_streak', 'dsa_last_date'),
        'Cloud': ('cloud_streak', 'cloud_last_date'),
        'Project': ('project_streak', 'project_last_date'),
    }
    streak_field, date_field = field_map[category]
    current = getattr(streak, streak_field)
    last_date = getattr(streak, date_field)

    if last_date == today:
        return

    if last_date == today - timedelta(days=1):
        setattr(streak, streak_field, current + 1)
    else:
        setattr(streak, streak_field, 1)

    setattr(streak, date_field, today)


def update_streaks(today=None):
    today = today or get_today()
    streak, _ = Streak.objects.get_or_create(id=1)

    reset_stale_streaks(streak, today)

    if category_tasks_complete(today, 'DSA'):
        _update_category_streak(streak, 'DSA', today)

    if category_tasks_complete(today, 'Cloud'):
        _update_category_streak(streak, 'Cloud', today)

    if category_tasks_complete(today, 'Project'):
        _update_category_streak(streak, 'Project', today)

    all_complete = all(
        category_tasks_complete(today, category)
        for category in ('DSA', 'Cloud', 'Project')
    )
    has_all_categories = all(
        DailyTask.objects.filter(task_date=today, category=category).exists()
        for category in ('DSA', 'Cloud', 'Project')
    )

    if all_complete and has_all_categories:
        if streak.overall_last_date != today:
            if streak.overall_last_date == today - timedelta(days=1):
                streak.overall_streak += 1
            else:
                streak.overall_streak = 1
            streak.overall_last_date = today

    streak.save()
    return streak


def get_circuit_progress(today=None):
    today = today or get_today()
    tasks = DailyTask.objects.filter(task_date=today)
    total = tasks.count()
    if total == 0:
        return 0
    completed = tasks.filter(completed=True).count()
    return int((completed / total) * 100)


def get_active_circuit():
    today = get_today()
    circuit, _ = Circuit.objects.get_or_create(
        id=1,
        defaults={
            'name': Circuit.CIRCUITS[0]['name'],
            'country': Circuit.CIRCUITS[0]['country'],
            'circuit_index': 0,
            'started_at': today,
        },
    )

    if not circuit.started_at:
        circuit.started_at = today
        circuit.save(update_fields=['started_at'])

    days_elapsed = (today - circuit.started_at).days
    rotations = days_elapsed // CIRCUIT_ROTATION_DAYS
    target_index = rotations % len(Circuit.CIRCUITS)

    if circuit.circuit_index != target_index:
        circuit_data = Circuit.CIRCUITS[target_index]
        circuit.circuit_index = target_index
        circuit.name = circuit_data['name']
        circuit.country = circuit_data['country']
        circuit.started_at = circuit.started_at + timedelta(days=rotations * CIRCUIT_ROTATION_DAYS)
        circuit.save()

    circuit.progress = get_circuit_progress(today)
    circuit.save(update_fields=['progress'])
    return circuit


def check_achievements(streak=None, circuit=None):
    ensure_achievements()
    today = get_today()

    if DailyTask.objects.filter(completed=True).exists():
        award_achievement('first-task')

    from .models import DSAProgress

    if DSAProgress.objects.filter(completed=True).exists():
        award_achievement('first-dsa')

    if CloudTopic.objects.filter(category='AWS', status='completed').exists():
        award_achievement('first-aws')

    streak = streak or Streak.objects.filter(id=1).first()
    if streak:
        if streak.overall_streak >= 7:
            award_achievement('7-day-streak')
        if streak.overall_streak >= 30:
            award_achievement('30-day-streak')

    circuit = circuit or Circuit.objects.filter(id=1).first()
    if circuit and circuit.name == 'Singapore GP' and circuit.progress >= 100:
        award_achievement('singapore-champion')


def seed_cloud_topics():
    for category, topics in CLOUD_TOPICS.items():
        for topic_name in topics:
            CloudTopic.objects.get_or_create(
                category=category,
                topic_name=topic_name,
                defaults={'status': 'not_started', 'completed': False},
            )
