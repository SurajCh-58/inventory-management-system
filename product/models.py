from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=8,decimal_places=2)
    stock=models.PositiveIntegerField()
    is_active=models.BooleanField(default=True)
    description=models.TextField(blank=True,null=True)

    def __str__(self):
        return self.name