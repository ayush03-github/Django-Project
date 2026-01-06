from django.shortcuts import render
from formapp.forms import CarsForm

# Create your views here.
def index(request):
    form = CarsForm()
    if request.method == 'POST':
        form = CarsForm(request.POST)
        if form.is_valid():
            print(f"validation successful")
            print(f'name of the car is {form.cleaned_data['name']}')
            print(form.cleaned_data['model'])
            print(form.cleaned_data['color'])
            print(form.cleaned_data['description'])
            print(form.cleaned_data['origin'])
            print(form.cleaned_data['launchYear'])
            form.save()

    return render(request,"index.html", {"form":form}) 