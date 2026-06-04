from django.db import models

# Create your models here.

class CategoryModel(models.Model):
    name = models.CharField(max_length=255, null=True)
    
    def __str__(self):
        return self.name

class ProductDataModel(models.Model):
    STATUS = [
        ('Available', 'Available'),
        ('Out of Stock', 'Out of Stock')
    ]
    name = models.CharField(max_length=255, null=True)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    price = models.FloatField(null=True)
    qty = models.PositiveIntegerField(null=True)
    image = models.ImageField(upload_to='media/product', null=True)
    status = models.CharField(max_length=20, choices=STATUS, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name}, {self.status}"
