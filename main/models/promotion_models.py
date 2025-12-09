from django.db import models
from django.db.models import ForeignKey

from main.models import Product

class Aksiya(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    discount = models.IntegerField()
    product = ForeignKey(Product, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.title