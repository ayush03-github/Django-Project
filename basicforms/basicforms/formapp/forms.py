from django import forms
from formapp.models import car

class CarsForm(forms.ModelForm):
    class Meta:
        model = car
        fields  = "__all__"