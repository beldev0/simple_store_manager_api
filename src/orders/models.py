from django.db import models

from products.models import Products
from users.models import Users

# Create your models here.
class Article(models.Model):
    produit = models.ForeignKey(Products, on_delete=models.CASCADE)
    qte = models.IntegerField()

class Orders(models.Model):
    client = models.ForeignKey(Users, on_delete=models.CASCADE)
    articles = models.ManyToManyField(Article, related_name='article')
