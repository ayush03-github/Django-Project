from django.shortcuts import render
from learnapp.forms import UserForm,UserProfileForm

# Create your views here.
def registration(request):
    form1 = UserForm()
    form2 = UserProfileForm()
    if request.method == 'POST':
        form1 = UserForm(request.POST)
        form2 = UserProfileForm(request.POST,request.FILES)
        if form1.is_valid() and form2.is_valid():
            user = form1.save()
            user.set_password(user.password)
            user.save()
            
            profile = form2.save(commit = False)
            profile.user = user
            user.save()
            registered = True
        else:
            form1 = UserForm()
            form2 = UserProfileForm
        context = {
            'form1':form1,
            'form2':form2,
            'registered' : registered
        }
        return render(request,"registration.html",context)
    
def user_login(request):
    return render(request,'login.html')

def user_logout(request):
    logout(request)
    return redirect("login")