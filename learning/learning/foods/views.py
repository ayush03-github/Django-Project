from django.shortcuts import render,redirect
from foods.models import FoodItems
from foods.forms import AddFoodForm

# Create your views here.
def food_details(request,id=0):
    #take the single food item details based on the id
    fooditem = FoodItems.objects.get(id=id)
    return render(request,"foods/foodDetails.html",{'fooditem':fooditem})

def allFood(request):
    fooditem=FoodItems.objects.all()
    return render(request,"foods/allfood.html",{'fooditem':fooditem})

# def addnewfood(request):
#     if request.method == "POST":
#         FoodItems.objects.create(
#             name=request.POST['name'],
#             price=request.POST['price'],
#             rating=request.POST['rating'],
#             category=request.POST['category'],
#             description=request.POST['description'],
#             food_img=request.FILES.get('food_img')
#         )
#         return redirect('allfood')
#     return render(request,"foods/addnewfood.html")

def category_foods(request,category):
    foods = FoodItems.objects.filter(category=category)

    context = {
        'foods':foods,
        'category':category
    }

    return render(request,'foods/category.html',context)

def addnewfood(request):
    if request.method == "POST":
        form = AddFoodForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('allfood')
    else:
        form = AddFoodForm()

    return render(request, "foods/addnewfood.html", {'form': form})
  

def customize(request):
    return render(request,"foods/customize.html")