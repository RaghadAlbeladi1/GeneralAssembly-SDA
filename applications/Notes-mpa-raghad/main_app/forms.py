from django import forms
from .models import Checklist

class ChecklistForm(forms.ModelForm):
    class Meta:
        model = Checklist
        fields = ['task']
        widgets = {
            'task': forms.TextInput(attrs={
                'placeholder': 'Add a new task...',
                'class': 'task-input'
            })
        }
