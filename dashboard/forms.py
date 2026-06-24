from django import forms

from .models import CloudTopic, DailyTask, DSAProgress, JournalEntry, ProjectTracker


class DailyTaskForm(forms.ModelForm):
    class Meta:
        model = DailyTask
        fields = ['task_name', 'category']
        widgets = {
            'task_name': forms.TextInput(attrs={
                'placeholder': 'Enter task name...',
                'class': 'form-input',
            }),
            'category': forms.Select(attrs={'class': 'form-select'}),
        }


class DSAForm(forms.ModelForm):
    class Meta:
        model = DSAProgress
        fields = ['problem_name', 'topic', 'difficulty', 'completed']
        widgets = {
            'problem_name': forms.TextInput(attrs={
                'placeholder': 'Problem name',
                'class': 'form-input',
            }),
            'topic': forms.Select(attrs={'class': 'form-select'}),
            'difficulty': forms.Select(attrs={'class': 'form-select'}),
            'completed': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = ProjectTracker
        fields = ['project_name', 'description', 'status', 'progress', 'start_date', 'end_date']
        widgets = {
            'project_name': forms.TextInput(attrs={'placeholder': 'Project name', 'class': 'form-input'}),
            'description': forms.Textarea(attrs={'placeholder': 'Description', 'class': 'form-textarea', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'progress': forms.NumberInput(attrs={'class': 'form-input', 'min': 0, 'max': 100}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
        }


class JournalForm(forms.ModelForm):
    class Meta:
        model = JournalEntry
        fields = ['date', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
            'notes': forms.Textarea(attrs={'placeholder': 'Write your notes...', 'class': 'form-textarea', 'rows': 5}),
        }


class CloudTopicStatusForm(forms.ModelForm):
    class Meta:
        model = CloudTopic
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select status-select'}),
        }
