from rest_framework.generics import ListAPIView
from product.serializers import ProductSerializer
from rest_framework.permissions import AllowAny
from product.models import Product
# Create your views here.

class ProductAPIView(ListAPIView):
    serializer_class=ProductSerializer
    permission_classes=[AllowAny]

    def get_queryset(self):
        return Product.objects.filter(is_active=True)