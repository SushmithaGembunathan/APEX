from django.db import models
from django.utils import timezone

class DSAProgress(models.Model):
    problem_name = models.CharField(max_length=200)
    topic = models.CharField(max_length=100)
    completed = models.BooleanField(default=False)

class CloudTopic(models.Model):
    topic_name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    completed = models.BooleanField(default=False)

class ProjectTracker(models.Model):
    project_name = models.CharField(max_length=200)
    progress = models.IntegerField(default=0)

class JournalEntry(models.Model):
    date = models.DateField(auto_now_add=True)
    notes = models.TextField()


class DailyTask(models.Model):
    category = models.CharField(max_length=50)

    task_name = models.CharField(max_length=200)

    completed = models.BooleanField(default=False)

    task_date = models.DateField(default=timezone.now)

    def __str__(self):
        return self.task_name


class Streak(models.Model):
    dsa_streak = models.IntegerField(default=0)
    cloud_streak = models.IntegerField(default=0)
    project_streak = models.IntegerField(default=0)
    overall_streak = models.IntegerField(default=0)

    def __str__(self):
        return f"Overall: {self.overall_streak}"


class Circuit(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    progress = models.IntegerField(default=0)

    def __str__(self):
        return self.name