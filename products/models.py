from django.db import models

# Create your models here.
class Product(models.Model):
    title = models.CharField(max_length= 300)
    des = models.TextField(null= True, blank= True)
    price = models.DecimalField(decimal_places=2, default=0.00, max_digits=10)