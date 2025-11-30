from django.db import models
from django.contrib.auth.models import User


# Create your models here.


# Model to represent a Tweet on Database 

class Tweet(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    topic = models.CharField(max_length=50, default='General')
    content = models.TextField(max_length=500)
    image = models.ImageField(upload_to='images/tweets/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return f"{self.title} by {self.user.username}"

