from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from .serializer import *
from .models import *
# Create your views here.

class CategoryViewset(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ProductViewset(ModelViewSet):
    queryset = Products.objects.all()
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return ProductReadSerializer
        return ProductWriteSerializer
