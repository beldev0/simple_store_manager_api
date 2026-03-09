from django.db import models

# Create your models here.
class Category(models.Model):
    nom = models.CharField(max_length=30)

class Products(models.Model):
    nom = models.CharField(max_length=30)
    stock = models.IntegerField()
    prix = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)