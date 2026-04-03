from django.shortcuts import render , redirect
from django.contrib.auth import authenticate, login

# Create your views here.

def login_view(request):
    if request.method == 'POST':
        userName = request.POST.get("userName")
        password = request.POST.get("password")
        print(userName, password)
        if userName and password:
            user = authenticate(request,username = userName, password = password)
            if user is not None:
                login(request, user)
                return redirect('/admin')
            else:
               return render(request, 'login.html', {"error": "Please Enter valid userName and password"})
        else:
             return render(request, 'login.html', {"error": "Please Enter userName and password"})   
    return render(request, "login.html")

# def register_view(request):
#     if request.method == 'POST':

    


#     return render()