from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from datetime import datetime


class User(AbstractUser):
    number = models.CharField(max_length=200,unique=True)
    password= models.CharField(max_length=200)
    is_logout = models.CharField(max_length=100,default=0)