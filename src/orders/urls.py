from rest_framework.routers import DefaultRouter
from .views import *

article_router = DefaultRouter()
article_router.register('article', ArticleViewSet)

urlpatterns = article_router.urls

order_router = DefaultRouter()
order_router.register('orders', OrdersViewset)

urlpatterns += order_router.urls
