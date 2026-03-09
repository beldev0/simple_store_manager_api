from rest_framework import serializers
from products.serializer import ProductReadSerializer
from users.serializer import UserSerializer
from .models import *

class ArticleReadSerializer(serializers.ModelSerializer):
    produit = ProductReadSerializer()
    class Meta:
        model = Article
        fields = "__all__"

class ArticleWriteSerializer(serializers.ModelSerializer):
    produit = serializers.PrimaryKeyRelatedField(queryset=Products.objects.filter(stock__gt=0))
    class Meta:
        model = Article
        fields = "__all__"
    
    def validate(self, data):
        if(self.instance): 
            produit = self.instance.produit
            total = produit.stock + self.instance.qte
            print('total =', total)

            if data['qte'] > total :
                raise serializers.ValidationError('Il ne reste que : ' + str(total))
            
            return data

        if data['qte'] < 0:
            raise serializers.ValidationError("Buy or let")
        
        if data['qte'] > data['produit'].stock :
            raise serializers.ValidationError('Quantité restante insuffisant : ' + str(data['produit'].stock))
        return data



class OrderReadSerializer(serializers.ModelSerializer):
    prix_total = serializers.FloatField()
    client = UserSerializer()
    articles = ArticleReadSerializer(many=True)
    class Meta:
        model = Orders
        fields = "__all__"

class OrderWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Orders
        fields = ['articles', 'client']