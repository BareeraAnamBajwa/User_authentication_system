from django.db import models


# Create your models here.

class User (models.Model):
    username= models.CharField(max_length=100)
    bio = models.TextField(blank= True, null=True)
    gmail =models.EmailField(unique=True)
    password= models.CharField(max_length=50)


    def __str__(self):
        return self.gmail
