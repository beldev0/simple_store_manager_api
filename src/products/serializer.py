from rest_framework import serializers

from.models import Category, Products

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"
    

class ProductWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Products
        fields = ["nom", "stock", "prix", "category"]

    def validate_stock(self, value):
        if value < 0 :
            raise serializers.ValidationError("You can't have a negative stock")
        return value
    
    def validate_prix(self, value):
        if value <= 0 :
            raise serializers.ValidationError("Invalide price")
        
        return value
    
class ProductReadSerializer(serializers.ModelSerializer):
    # category = CategorySerializer(read_only=True)
    class Meta:
        model = Products
        fields = "__all__"