from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import FoodTypeViewSet, MenuItemViewSet

router = DefaultRouter()
router.register('types', FoodTypeViewSet)
router.register('items', MenuItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]