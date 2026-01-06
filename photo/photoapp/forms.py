from django import forms
from photoapp.models import userDetails

class userForm(forms.ModelForm):
    class Meta:
        model = userDetails 
        fields = "__all__"