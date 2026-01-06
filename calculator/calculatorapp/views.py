from django.shortcuts import render

# Create your views here.
def calci(request):
    return render(request,"calci.html")

def result(request):
    return render(request,"result.html")