from django.conf import settings
from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    bio = models.TextField(null=True,blank=True)
    avatar = models.ImageField(upload_to="media/avatar_image/", blank=True, null=True)
    
    def __str__(self):
        return self.user.username
    
    @property
    def projects(self):
        # Access Portfolio easily: profile.projects
        return self.user.portfolios.all()
    
    
