from django.db import models

# Create your models here.
class Users(models.Model):
    nom = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    addresse = models.CharField(max_length=120)