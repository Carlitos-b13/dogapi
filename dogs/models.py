from django.db import models

class Dog(models.Model):

    name = models.CharField(max_length=100)
    breed = models.CharField(max_length=100)
    age = models.IntegerField()
    size = models.CharField(max_length=50)
    weight = models.FloatField()
    color = models.CharField(max_length=50)

    vaccinated = models.BooleanField(default=False)
    adopted = models.BooleanField(default=False)

    energy = models.CharField(max_length=50)
    gender = models.CharField(max_length=20)

    def __str__(self):
        return self.name