from django.db import models
from django.contrib.auth.models import User
# Create your models here. 

class Blogs(models.Model):
    image = models.ImageField(upload_to='images/',blank=True,null=True)
    username = models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    blog_title = models.CharField(null=True)
    text = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True,null=True)
    def __str__(self):
        return "This blog published by {username}"