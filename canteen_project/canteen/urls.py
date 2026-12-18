from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'types', views.FoodTypeViewSet)
router.register(r'items', views.MenuItemViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('', views.menu_list, name='menu_list'),
    path('add/', views.add_item, name='add_item'),
    path('edit/<int:pk>/', views.edit_item, name='edit_item'),
    path('delete/<int:pk>/', views.delete_item, name='delete_item'),
]