from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Post(models.Model):
    title=models.CharField(max_length=150)
    desc=models.TextField()
    # author = models.ForeignKey(User, default='None',on_delete=models.CASCADE)
    # image = models.ImageField(upload_to='blog_images/', blank=True, null=True)  # New field
    # created_at = models.DateTimeField(auto_now_add=True)

    # def __str__(self):
    #     return self.title
    #to make this visible in admin panel we have to register model in admin.py