from rest_framework import serializers
from .models import FoodType, MenuItem


class FoodTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodType
        fields = ['id', 'name']


class MenuItemSerializer(serializers.ModelSerializer):
    food_type_name = serializers.CharField(source='food_type.name', read_only=True)

    class Meta:
        model = MenuItem
        fields = ['id', 'name', 'price', 'food_type', 'food_type_name', 'is_available']