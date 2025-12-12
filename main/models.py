from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=150)
    genre = models.CharField(max_length=100)
    year = models.PositiveIntegerField()

    def __str__(self):
        return self.title


class Product(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField(default=0)

    def __str__(self):
        return self.name