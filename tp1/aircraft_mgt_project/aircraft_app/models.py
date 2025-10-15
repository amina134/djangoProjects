from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=50)
    description=models.CharField(max_length=300)
    price=models.FloatField()
    category=models.CharField(max_length=200)
    stock_quantity=models.IntegerField()
    creation_date=models.DateField()

class Customer(models.Model):
    name=models.CharField(max_length=50)
    lastname=models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=50,unique=True)
    adress=models.CharField(max_length=50)
    registration_date=models.DateField()

class Prder(models.Model):
    customer_reference=models.CharField(max_length=50)
    total_amount=models.FloatField()
    status=models.CharField(max_length=50)
    order_date=models.DateField()