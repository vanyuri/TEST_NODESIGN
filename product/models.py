from django.db import models


class Product(models.Model):
    product_name = models.CharField(max_length=30)
    quantity = models.IntegerField(max_length=30)
    price = models.IntegerField(max_length=30)
    PRODUCT_TYPE_CHOICES = [
        ('Electronics', 'Electronics'),
        ('Clothing', 'Clothing'),
        ('Food', 'Food'),
    ]
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name


