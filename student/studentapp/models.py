from django.db import models

# Create your models here.
class STUDENT(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    address = models.CharField()
    phone = models.PositiveIntegerField()
    USN = models.CharField()
    marks = models.PositiveIntegerField()

    def  __str__(self):
        return self.name + " " + str(self.marks)
 