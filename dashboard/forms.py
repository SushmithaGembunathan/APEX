from django import forms
from .models import DSAProgress

class DSAForm(forms.ModelForm):
    class Meta:
        model = DSAProgress
        fields = "__all__"