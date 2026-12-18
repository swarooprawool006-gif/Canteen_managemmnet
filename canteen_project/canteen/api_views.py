from rest_framework import viewsets
from .models import FoodType, MenuItem
from .serializers import FoodTypeSerializer, MenuItemSerializer


class FoodTypeViewSet(viewsets.ModelViewSet):
    queryset = FoodType.objects.all()
    serializer_class = FoodTypeSerializer


class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.select_related('food_type').all()
    serializer_class = MenuItemSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        food_type = self.request.query_params.get('type')
        if food_type:
            queryset = queryset.filter(food_type__name__iexact=food_type)
        return queryset