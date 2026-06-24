from django.db import models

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