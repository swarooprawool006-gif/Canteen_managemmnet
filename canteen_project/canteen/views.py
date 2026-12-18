from django.shortcuts import render, redirect, get_object_or_404
from .models import MenuItem, FoodType
from .forms import MenuItemForm

def menu_list(request):
    food_type_filter = request.GET.get('type')
    items = MenuItem.objects.select_related('food_type').all()
    if food_type_filter:
        items = items.filter(food_type__name=food_type_filter)
    types = FoodType.objects.all()
    return render(request, 'canteen/menu_list.html', {
        'items': items,
        'types': types,
        'selected_type': food_type_filter,
    })

def add_item(request):
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm()
    return render(request, 'canteen/item_form.html', {'form': form, 'title': 'Add Menu Item'})

def edit_item(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm(instance=item)
    return render(request, 'canteen/item_form.html', {'form': form, 'title': 'Edit Menu Item'})

def delete_item(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('menu_list')
    return render(request, 'canteen/confirm_delete.html', {'item': item})

from rest_framework import viewsets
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