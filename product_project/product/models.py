from django.db import models

# Create your models here.

class ProductModel(models.Model):
    STATUS = [
        ('stock', 'stock'),
        ('out of stock', 'out of stock')
    ]
    product_name = models.CharField(max_length=255, null=True)
    brand = models.CharField(max_length=255, null=True)
    price = models.PositiveIntegerField(null=True)
    qty = models.PositiveIntegerField(null=True)
    image = models.ImageField(upload_to='media/product', null=True)
    status = models.CharField(max_length=50, choices=STATUS, null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    
    def __str__(self):
        return f'{self.product_name}-{self.brand}'
