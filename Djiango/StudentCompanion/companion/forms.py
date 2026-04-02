from django import forms
from .models import Task, WellnessEntry

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'due_date']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }

class WellnessForm(forms.ModelForm):
    class Meta:
        model = WellnessEntry
        fields = ['mood', 'notes']