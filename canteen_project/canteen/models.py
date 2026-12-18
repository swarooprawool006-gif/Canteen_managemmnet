from django.db import models

class FoodType(models.Model):
    TYPE_CHOICES = [
        ('Veg', 'Veg'),
        ('Non-Veg', 'Non-Veg'),
    ]
    name = models.CharField(max_length=10, choices=TYPE_CHOICES, unique=True)

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    food_type = models.ForeignKey(FoodType, on_delete=models.CASCADE, related_name='items')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.food_type.name}) - ₹{self.price}"