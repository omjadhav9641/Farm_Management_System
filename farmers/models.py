from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

class Test(models.Model):
    name = models.CharField(max_length=100)

class Farming(models.Model):
    farmingtype = models.CharField(max_length=100)

class AddAgroProducts(models.Model):
    username = models.CharField(max_length=50)
    email = models.EmailField()
    productname = models.CharField(max_length=100)
    productdesc = models.TextField()
    price = models.IntegerField()

class Trig(models.Model):
    fid = models.CharField(max_length=100)
    action = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

class Register(models.Model):
    farmername = models.CharField(max_length=50)
    adharnumber = models.CharField(max_length=20)
    age = models.IntegerField()
    gender = models.CharField(max_length=50)
    phonenumber = models.CharField(max_length=12)
    address = models.CharField(max_length=50)
    farming = models.CharField(max_length=50)
