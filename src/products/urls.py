from rest_framework.routers import DefaultRouter
from .views import *

Productrouter = DefaultRouter()
Productrouter.register('products', ProductViewset)
urlpatterns = Productrouter.urls

Catrouter = DefaultRouter()
Catrouter.register('category', CategoryViewset)
urlpatterns += Catrouter.urls
