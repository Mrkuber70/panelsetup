from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from rest_framework.authtoken.models import Token
from django.contrib.auth.decorators import login_required

# HTML login page
def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            token, _ = Token.objects.get_or_create(user=user)
            return render(request, 'login.html', {"token": token.key, "success": True})
        else:
            return render(request, 'login.html', {"error": "Invalid Credentials"})
    return render(request, 'login.html')

# Logout
@login_required
def logout_view(request):
    request.user.auth_token.delete()
    logout(request)
    return redirect('/login/')


# home 
def home_page(request):
    return render(request,"home_page.html")

# city name page

def city(request):
    return render(request,"city.html")

# chennai

def chennai(request):
    return render(request,"chennai.html")

# coimbatore

def coimbatore(request):
    return render(request,"coimbatore.html")

# ooty

def ooty(request):
    return render(request,"ooty.html")

# kodaikanal

def kodaikanal(request):
    return render(request,"kodaikanal.html") 

# thiruvallur

def thiruvallur(request):
    return render(request,"thiruvallur.html") 

#salem

def salem(request):
    return render(request,"salem.html") 

# kanyakumari

def kanyakumari(request):
    return render(request,"kanyakumari.html") 

# thiruvarur

def thiruvarur(request):
    return render(request,"thiruvarur.html") 

# dindugal
def dindugal(request):
    return render(request,"dindugal.html") 

# madurai
def madurai(request):
    return render(request,"madurai.html") 

# tanjore

def tanjore(request):
    return render(request,"tanjore.html") 
                                                                                                                                                                                                                                    
# theni
def theni(request):
    return render(request,"theni.html") 

# tuticorin
def tuticorin(request):
    return render(request,"tuticourin.html") 

# tirunelveli
def tirunelveli(request):
    return render(request,"tirunelveli.html") 

# cuddalore
def cuddalore(request):
    return render(request,"cuddalore.html") 

# thiruvannamalai
def thiruvannamalai(request):
    return render(request,"thiruvannamalai.html") 

# virudhunagar
def virudhunagar(request):
    return render(request,"virudhunagar.html") 

# vilupuram
def vilupuram(request):
    return render(request,"vilupuram.html") 