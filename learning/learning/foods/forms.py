from django import forms
from foods.models import FoodItems


class AddFoodForm(forms.ModelForm):
    class Meta:
        model = FoodItems
        fields = [
            'name',
            'price',
            'rating',
            'category',
            'description',
            'food_img'
        ]