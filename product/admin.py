from django.contrib import admin
from product.models import Product
from unfold.admin import ModelAdmin
# Register your models here.

@admin.register(Product)
class ProductAdmin(ModelAdmin):
    list_display=['id','name','price','stock','is_active','description']