from django.db import models

# Create your models here.
class Produce(models.Model):
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=250)
    price = models.FloatField()

    def __str__(self):
        return self.name