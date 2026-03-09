from django.shortcuts import render
from .serializer import *
from .models import *
from rest_framework.viewsets import ModelViewSet
from django.db.models import Sum, F, FloatField
from rest_framework.response import Response

# Create your views here.
class ArticleViewSet(ModelViewSet):
    queryset = Article.objects.all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return ArticleReadSerializer
        return ArticleWriteSerializer
    
    def perform_create(self, serializer):
        serializer.save(**serializer.validated_data)
        produit = serializer.validated_data.get('produit')
        produit.stock -= serializer.validated_data.get('qte')
        produit.save()

    def perform_update(self, serializer):
        to_add_stock = serializer.instance.qte - serializer.validated_data.get('qte')

        p = Products.objects.get(id=serializer.instance.produit.id)
        p.stock += to_add_stock

        serializer.save()
        p.save()

    def perform_destroy(self, instance):
        produit = Products.objects.get(id=instance.produit.id)
        produit.stock += instance.qte
        produit.save()
        instance.delete()



class OrdersViewset(ModelViewSet):
    queryset = Orders.objects.all()
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve'] :
            return OrderReadSerializer
        return OrderWriteSerializer
    

    def get_queryset(self):
        return Orders.objects.annotate(
            prix_total=Sum(
                F('articles__qte') * F('articles__produit__prix')
            )
        )
    
    def perform_destroy(self, instance):
        for article in instance.articles.all():
           produit = article.produit
           qte = article.qte
           produit.stock += qte
           produit.save()

        return super().perform_destroy(instance)    
