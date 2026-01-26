from django.db import models

Categories = [
    ("PIZZA","Pizza"),
    ("PASTA","Pasta"),
    ("BURGER","Burger"),
    ("FRENCH FRIES","French Fries"),
    ("DESSERTS","Desserts"),
    ("BIRIYANI","Biriyani")
]



# Create your models here.
class FoodItems(models.Model):
    name=models.CharField( max_length=100)
    price=models.FloatField()
    rating=models.FloatField()
    food_img=models.ImageField(upload_to='foodimg/',blank=True,null=True)
    category = models.CharField(max_length=100,choices=Categories)
    description=models.TextField()

    def __str__(self):
        return self.name


class SizeChart(models.Model):
    size_type = models.CharField(max_length=100)
    size_in_cm = models.CharField(max_length=100)
    price = models.PositiveIntegerField()

class Basetype(models.Model):
    basename = models.CharField(max_length=100)
    base_img = models.ImageField(upload_to='baseimg/',blank=True,null=True)

class Topping(models.Model):
    tname = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
    topping_img = models.ImageField(upload_to='topimg/',blank=True,null=True)

class Sauce(models.Model):
    sname = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    simage = models.ImageField(upload_to='sauimg/',blank=True,null=True)


class customize_options(models.Model):
    food_type = models.CharField(max_length=100,choices=Categories)
    size_type = models.ForeignKey(SizeChart,related_name="sizecharts",on_delete=models.CASCADE)
    base_type = models.ForeignKey(Basetype,related_name="basetypes",on_delete=models.CASCADE)
    toppings_type = models.ForeignKey(Topping,related_name="toppings",on_delete=models.CASCADE)
    sauce_type = models.ForeignKey(Sauce,related_name="sauces",on_delete=models.CASCADE)