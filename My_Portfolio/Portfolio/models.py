from django.conf import settings
from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Portfolio(models.Model):
    
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, \
                                   related_name='portfolios')
    title = models.CharField(max_length=100)
    description = models.TextField()
    technology = models.CharField(max_length=100, blank=True)
    github_link = models.URLField(blank=True, null=True)
    uploaded_on = models.DateTimeField(auto_now_add=True)
    preview_img = models.ImageField(upload_to="media/project_images/", null=True, \
                                    blank=True)

    def __str__(self):
        return f"""{self.title} by {self.created_by.username}"""
    
# class ContactMessage(models.Model):
#     name = models.CharField(max_length=150)
#     email = models.EmailField()
#     message = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)
#
#     def __str__(self):
#         return f"Message from {self.name} ({self.email})"
#
#
#
#
    
    
    
