from django import forms
from .models import DSAProgress
from .models import DailyTask

class DSAForm(forms.ModelForm):
    class Meta:
        model = DSAProgress
        fields = "__all__"

class DailyTaskForm(forms.ModelForm):

    class Meta:
        model = DailyTask

        fields = [
            "category",
            "task_name"
        ]