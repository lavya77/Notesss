from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Tasks(models.Model):
    title=models.CharField(max_length=500)
    content=models.TextField()
    img=models.ImageField(blank=True,null=True)
    date_created=models.DateTimeField()

    def __str__(self):
        return self.title