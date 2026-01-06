from django.shortcuts import render

# Create your views here.
def index(request):
    details = {
        "name":"python",
        "cities":["bangalore","mumbai","pune"],
        "mobiles":(
            {"model":"f21","color":"black","price":109000,"brand":"samsung","rating":3.8},
            {"model":"s22","color":"white","price":119999,"brand":"samsung","rating":3.4},
            {"model":"s23","color":"blue","price":139999,"brand":"samsung","rating":3.7},
            {"model":"s24","color":"brown","price":129999,"brand":"samsung","rating":4.2}
        )

    }
    return render(request,"index.html", context=details)

def contact(request):
    return render(request,"contact.html")

def aboutUs(request):
    return render(request,"aboutUs.html")

def dashboard(request):
    return render(request,"dashboard.html")

def result(request):
    n1 = int(request.POST['num1'])
    n2 = int(request.POST['num2'])
    res = n1 + n2
    return render(request,"result.html",{'res':res})

