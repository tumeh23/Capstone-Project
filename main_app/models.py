from django.db import models

# Create your models here.
from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.FloatField()
    stock = models.IntegerField(default=0)
    image = models.ImageField(upload_to='products')
    color = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name

class Cart(models.Model):
    product =  models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    session_key = models.CharField(max_length=100, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"
    
class UserInfo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    city = models.CharField(max_length=50)
    address = models.CharField(max_length=50)

    def __str__(self):
        if self.user:
            return self.user.username
        else:
            return self.full_name
        
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    user_info = models.ForeignKey(UserInfo, on_delete=models.SET_NULL, null=True, blank=True)
    products = models.ManyToManyField(Product, through='OrderItem')
    total_price = models.FloatField()
    is_delivered = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.user:
            return f"order user #{self.id} - {self.user.username}"
        elif self.user_info:
            return f"order Guest #{self.id} - {self.user_info.full_name}"
        return f"not found"
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.FloatField()

    def __str__(self):
        return f"{self.product.name} x{self.quantity}"




    