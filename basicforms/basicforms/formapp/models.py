from django.db import models

# Create your models here.
class car(models.Model):
    name = models.CharField(max_length=100)
    launchYear = models.IntegerField()
    model = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    origin = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
