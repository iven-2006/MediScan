from datetime import datetime
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render,redirect
from django.contrib.auth.models import User,Group
from django.contrib import messages
from django.contrib.auth import authenticate, login
from .models import *

# Create your views here.

def login_get(request):
    return render(request,'login.html')

def landing_get(request):
    return render(request, 'landing.html')

def login_post(request):
    username = request.POST["username"]
    password = request.POST["password"]
    print(username)
    print(password)


    user = authenticate(request, username = username, password = password)

    if user is not None:
         login(request,user)

         if user.groups.filter(name="admin").exists():
             return redirect("/myapp/admin_dashboard_get/")
         elif user.groups.filter(name="user").exists():
             return redirect("/myapp/user_dashboard_get/")
         elif user.groups.filter(name="pharmacy").exists():
             return redirect("/myapp/pharmacy_dash_get/")
         
         else:
             print("Not Authorized")
    else:
        print("Invalid Password")

def admin_dashboard_get(request):
    return render(request,"admin/dashboard.html")

def pharmacy_dash_get(request):
    return render(request,"pharmacy/pharmacy_dash.html")

def admin_view_pharmacy_get(request):
    obj = Pharmacy.objects.all()
    return render(request,"admin/view_pharmacy.html",{"obj":obj})


def admin_view_user_get(request):
    obj = UserProfile.objects.all()
    return render(request,"admin/view_user.html",{"obj":obj})

# def pharmacy_dashboard_get(request):
#     return render(request,"pharmacy/dashboard.html")

def pharmacy_register_get(request):
    return render(request,"pharmacy/register.html")

def user_register_get(request):
    return render(request,'user/register.html')

def user_dashboard_get(request):
    return render(request,'user/dashboard.html')

def pharmacy_register_post(request):
    name = request.POST["name"]
    email = request.POST["email"]
    phone = request.POST["phone"]
    address = request.POST["address"]
    place = request.POST["place"]
    latitude = request.POST["latitude"]
    longitude = request.POST["longitude"]
    licence_number = request.POST["licence_number"]
    licence = request.POST["licence"]
    pic = request.FILES['pic']
    password = request.POST["password"]
    confirm_password = request.POST["confirm_password"]

    fs= FileSystemStorage()
    time = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
    fs.save(time,pic)
    path = fs.url(time)
    
    
    
    if User.objects.filter(email=email).exists():
            return render(request,'user/register.html',{'message':'email already existed'})
        
    if password != confirm_password:
            return render(request,'user/register.html',{'message':'password is not same'})
    print('conditions')
    
    user = User.objects.create_user(username=email,email=email,password=password)
    
    group = Group.objects.get(name='pharmacy')
    user.groups.add(group)


    obj = Pharmacy()
    obj.name = name
    obj.email = email
    obj.phone = phone
    obj.address=address
    obj.pic= path
    obj.user = user
    obj.place = place
    obj.latitude = latitude
    obj.longitude = longitude
    obj.licence_number = licence_number
    obj.licence = licence
    obj.status = "PENDING"

    obj.save()
    return redirect('/myapp/login_get/')

def user_register_post(request):
    name = request.POST['name']
    phoneno = request.POST['phoneno']
    email = request.POST['email']
    address = request.POST["address"]
    password = request.POST['password']
    confirmpassword = request.POST['confirm_password']
    pic = request.FILES['pic']

    fs= FileSystemStorage()
    time = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
    fs.save(time,pic)
    path = fs.url(time)



    if User.objects.filter(email=email).exists():
        return render(request,'register.html',{'message':'email already existed'})
    
    if password != confirmpassword:
        return render(request,'register.html',{'message':'password is not same'})
    print('conditions')

    user = User.objects.create_user(username=email,email=email,password=password)

    group = Group.objects.get(name='user')
    user.groups.add(group)


    obj = UserProfile()
    obj.name = name
    obj.email = email
    obj.phone = phoneno
    obj.address=address
    obj.user = user
    obj.pic= path
    obj.save()
    return redirect('/myapp/login_get/')

    