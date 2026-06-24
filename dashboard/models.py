from django.db import models
from django.utils import timezone


class DSAProgress(models.Model):
    TOPIC_CHOICES = [
        ('Arrays', 'Arrays'),
        ('Strings', 'Strings'),
        ('Linked Lists', 'Linked Lists'),
        ('Stack', 'Stack'),
        ('Queue', 'Queue'),
        ('Trees', 'Trees'),
        ('Graphs', 'Graphs'),
        ('Dynamic Programming', 'Dynamic Programming'),
    ]
    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    problem_name = models.CharField(max_length=200)
    topic = models.CharField(max_length=100, choices=TOPIC_CHOICES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='Easy')
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.problem_name


class CloudTopic(models.Model):
    STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    topic_name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.category} - {self.topic_name}"


class ProjectTracker(models.Model):
    STATUS_CHOICES = [
        ('Planned', 'Planned'),
        ('Building', 'Building'),
        ('Completed', 'Completed'),
    ]

    project_name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Planned')
    progress = models.IntegerField(default=0)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.project_name


class JournalEntry(models.Model):
    date = models.DateField(default=timezone.now)
    notes = models.TextField()

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return str(self.date)


class DailyTask(models.Model):
    CATEGORY_CHOICES = [
        ('DSA', 'DSA'),
        ('Cloud', 'Cloud'),
        ('Project', 'Project'),
    ]

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    task_name = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    task_date = models.DateField(default=timezone.now)

    class Meta:
        ordering = ['category', 'task_name']

    def __str__(self):
        return self.task_name


class Streak(models.Model):
    dsa_streak = models.IntegerField(default=0)
    cloud_streak = models.IntegerField(default=0)
    project_streak = models.IntegerField(default=0)
    overall_streak = models.IntegerField(default=0)
    dsa_last_date = models.DateField(null=True, blank=True)
    cloud_last_date = models.DateField(null=True, blank=True)
    project_last_date = models.DateField(null=True, blank=True)
    overall_last_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Overall: {self.overall_streak}"


class Circuit(models.Model):
    CIRCUITS = [
        {'name': 'Singapore GP', 'country': 'Singapore'},
        {'name': 'Monaco GP', 'country': 'Monaco'},
        {'name': 'Silverstone GP', 'country': 'United Kingdom'},
        {'name': 'Suzuka GP', 'country': 'Japan'},
        {'name': 'Spa GP', 'country': 'Belgium'},
    ]

    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    progress = models.IntegerField(default=0)
    circuit_index = models.IntegerField(default=0)
    started_at = models.DateField(default=timezone.now)

    def __str__(self):
        return self.name


class Achievement(models.Model):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=10, default='🏅')
    description = models.CharField(max_length=255, blank=True)
    earned_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['earned_at', 'name']

    @property
    def is_earned(self):
        return self.earned_at is not None

    def __str__(self):
        return self.name
