from rest_framework import serializers
from product.models import Product

class ProductSerializer(serializers.ModelSerializer):
    stock_status=serializers.SerializerMethodField()
    class Meta:
        model=Product
        fields=['id','name','price','stock','is_active','description','stock_status']

    def get_stock_status(self,obj):
        return "Out_Of_Stock" if obj.stock==0 else "In_Stock"


