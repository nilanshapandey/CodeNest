from django import forms
from .models import StudentProjectSubmission

class StudentProjectSubmissionForm(forms.ModelForm):
    class Meta:
        model = StudentProjectSubmission
        fields = ['github_link']
        widgets = {
            'github_link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your GitHub repo link'
            })
        }

