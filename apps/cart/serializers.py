from rest_framework import serializers 
from apps.cart.models import Cart, CartItem
from apps.product.serializers import ProductSerializer


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only = True)
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ["cart", "quantity", "product", "subtotal"]
    
    def get_subtotal(self, obj):
        return self.product.price * self.quantity

class CartSerializer(serializers.ModelSerializer):
    item = ProductSerializer(read_only=True)



