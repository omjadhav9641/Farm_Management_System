from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse
from .models import *

def index(request):
    return render(request, 'index.html')

@login_required
def farmerdetails(request):
    query = Register.objects.all()
    return render(request, 'farmerdetails.html', {'query': query})

def agroproducts(request):
    query = AddAgroProducts.objects.all()
    return render(request, 'agroproducts.html', {'query': query})

@login_required
def addagroproduct(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        productname = request.POST.get('productname')
        productdesc = request.POST.get('productdesc')
        price = request.POST.get('price')
        product = AddAgroProducts(username=username, email=email, productname=productname, productdesc=productdesc, price=price)
        product.save()
        messages.info(request, "Product Added")
        return redirect('/agroproducts/')
    return render(request, 'addagroproducts.html')

@login_required
def triggers(request):
    query = Trig.objects.all()
    return render(request, 'triggers.html', {'query': query})

@login_required
def addfarming(request):
    if request.method == "POST":
        farmingtype = request.POST.get('farming')
        if Farming.objects.filter(farmingtype=farmingtype).exists():
            messages.warning(request, "Farming Type Already Exist")
            return redirect('/addfarming/')
        farming = Farming(farmingtype=farmingtype)
        farming.save()
        messages.success(request, "Farming Added")
    return render(request, 'farming.html')

@login_required
def delete(request, rid):
    farmer = Register.objects.get(id=rid)
    farmer.delete()
    messages.warning(request, "Slot Deleted Successful")
    return redirect('/farmerdetails/')

@login_required
def edit(request, rid):
    if request.method == "POST":
        farmername = request.POST.get('farmername')
        adharnumber = request.POST.get('adharnumber')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phonenumber = request.POST.get('phonenumber')
        address = request.POST.get('address')
        farmingtype = request.POST.get('farmingtype')
        farmer = Register.objects.get(id=rid)
        farmer.farmername = farmername
        farmer.adharnumber = adharnumber
        farmer.age = age
        farmer.gender = gender
        farmer.phonenumber = phonenumber
        farmer.address = address
        farmer.farming = farmingtype
        farmer.save()
        messages.success(request, "Slot is Updated")
        return redirect('/farmerdetails/')
    farmer = Register.objects.get(id=rid)
    farming = Farming.objects.all()
    return render(request, 'edit.html', {'posts': farmer, 'farming': farming})

def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(email=email).exists():
            messages.warning(request, "Email Already Exist")
            return render(request, 'signup.html')
        user = User(username=username, email=email)
        user.set_password(password)
        user.save()
        messages.success(request, "Signup Success Please Login")
        return render(request, 'login.html')
    return render(request, 'signup.html')

def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user:
            login(request, user)
            messages.success(request, "Login Success")
            return redirect('/')
        else:
            messages.warning(request, "Invalid credentials")
            return render(request, 'login.html')
    return render(request, 'login.html')

@login_required
def logout_view(request):
    logout(request)
    messages.warning(request, "Logout Successful")
    return redirect('/login/')

@login_required
def register(request):
    farming = Farming.objects.all()
    if request.method == "POST":
        farmername = request.POST.get('farmername')
        adharnumber = request.POST.get('adharnumber')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phonenumber = request.POST.get('phonenumber')
        address = request.POST.get('address')
        farmingtype = request.POST.get('farmingtype')
        farmer = Register(farmername=farmername, adharnumber=adharnumber, age=age, gender=gender, phonenumber=phonenumber, address=address, farming=farmingtype)
        farmer.save()
        return redirect('/farmerdetails/')
    return render(request, 'farmer.html', {'farming': farming})

def test(request):
    try:
        Test.objects.all()
        return render(request, 'test.html', {'message': 'My database is Connected'})
    except:
        return render(request, 'test.html', {'message': 'My db is not Connected'})
