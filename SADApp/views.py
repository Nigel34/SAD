from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from pyexpat.errors import messages
from django.contrib import messages
from django.contrib.auth import authenticate, login




# Create your views here.
def index(request):
    return render(request,'index.html')
def forgot(request):
    return render(request, 'forgot.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import IntegrityError


def register(request):

    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        password = request.POST['new_password']
        confirm_password = request.POST['confirm_password']

        # Check passwords
        if password == confirm_password:

            if User.objects.filter(username=email).exists():
                messages.error(request, "Email already exists")
                return redirect('/register')

            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )

            user.save()

            messages.success(request, "Account created successfully")
            return redirect('/home')

        else:
            messages.error(request, "Passwords do not match")
            return redirect('/register')

    return render(request, 'register.html')


def user_login(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        # Check if the user exists
        if user is not None:
            login(request, user)
            messages.success(request, "You are now logged in!")
            return redirect('/login')   # redirect after login

        else:
            messages.error(request, "Invalid login credentials")
            return render(request, 'Login.html')

    # THIS FIXES YOUR ERROR
    return render(request, 'Login.html')


