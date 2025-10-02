from django.contrib.auth.models import User
from .models import Tasks
from django import form

class TasksForm(form.ModelForm):
    class Meta:
        model =Tasks
        fields=['title','content','img']
        
