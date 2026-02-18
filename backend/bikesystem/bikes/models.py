from django.db import models

class Bike(models.Model):
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=50)
    price = models.IntegerField()
    mileage = models.IntegerField()
    engine = models.IntegerField()
    emi = models.IntegerField()

    def __str__(self):
        return self.name
