from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class UserDetails(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)

    #additional fields
    phone = models.BigIntegerField()
    address = models.CharField()
    street = models.CharField()
    city = models.CharField()
    zipcode = models.CharField()
    userpic = models.ImageField(upload_to='userimg/',blank=True,null=True)
