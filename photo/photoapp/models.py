from django.db import models

# Create your models here.
class userDetails(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    comment = models.CharField(max_length=500)
    img = models.ImageField(upload_to='media/', blank=True, null=True)
    
