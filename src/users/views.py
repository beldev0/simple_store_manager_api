from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet
from .models import Users
from .serializer import UserSerializer
# Create your views here.
class UserViewSet(ModelViewSet):
    queryset = Users.objects.all()
    serializer_class = UserSerializer
