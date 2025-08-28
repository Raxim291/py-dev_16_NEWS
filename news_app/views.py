from django.shortcuts import render,get_object_or_404,render,redirect
from .models import news_type
from django.http import HttpResponse
from .forms import RegistrationForms,LoginForm 
from django.contrib.auth import login,logout 
# Create your views here.
def homepage(request):
    types=news_type.objects.all()
    
    context={
        'tur':types
    
    }
    return render(request,'home.html',context)

def detail(request,id):
    pro=get_object_or_404(news_type,id=id)
    return render(request,'detail.html',{'raxim':pro})

def regis(request):
    
    if request.method=='POST':
        forms=RegistrationForms(request.POST)
        
        if forms.is_valid():
            user=forms.save()
            login(request,user)
            return redirect('home')
    else:
        forms=RegistrationForms()
    context={
        'forms':forms

    }

    
    return render(request,'registration.html',context) 




def log_in(request):
    
    if request.method=='POST':
        forms=LoginForm(request,request.POST)
        if forms.is_valid():
            user=forms.get_user()
            login(request,user)
            return redirect('home')
    else:
        forms=LoginForm()
    context={
        'forms':forms

    }

    
    return render(request,'login.html',context) 

def log_out(request):
    logout(request)
    return redirect('home')





































