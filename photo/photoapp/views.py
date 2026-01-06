from django.shortcuts import render
from photoapp.forms import userForm
from photoapp.models import userDetails

# Create your views here.
def index(request):
    form = userForm()

    if request.method == "POST":
        form = userForm(request.POST, request.FILES)

        if form.is_valid():
            print("Validation Successful")
            form.save()


    return render(request,"index.html",{'form':form})

def display(request):
    userdata = userDetails.objects.all()
    return render(request,"display.html",{"userdata":userdata})

def profile(request):
    return render(request,"profile.html")
