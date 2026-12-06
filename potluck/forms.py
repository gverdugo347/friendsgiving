from django import forms
from .models import Dish

class DishForm(forms.ModelForm):
    class Meta:
        model = Dish
        fields = ["friend", "name", "category", "prep_minutes", "servings", "allergens"]
        