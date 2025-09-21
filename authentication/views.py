from django.shortcuts import render, redirect
from .forms import Auth
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
# Create your views here.

def register(request):
    form=Auth()
    if request.method=="POST":
        form=Auth(request.POST)
        if form.is_valid():
            form.save()
            return redirect('log') 
    context={
        'form':form
    }        
    return render(request,'register.html',context)


def log_in(request):
    msg=''
    if request.method=="POST":
        username=request.POST.get('un')
        password=request.POST.get('pswd')
        try:
            a=User.objects.get(username=username)
        except:
            msg='User not found please go for register'
        User=authenticate(request,username=username,password=password)

        if User:
            login(request,User) 
            return redirect('home')
        else:
            msg='Password is incorrect check..'
    context={
        'msg':msg
    }            
    return render(request,'login.html',context)

def log_out(request):
    logout(request)
    return redirect('log')

