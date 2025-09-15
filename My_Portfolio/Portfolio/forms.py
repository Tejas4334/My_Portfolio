from django import forms
from .models import Portfolio

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Portfolio
        fields = ['title','description','technology','github_link','preview_img',]