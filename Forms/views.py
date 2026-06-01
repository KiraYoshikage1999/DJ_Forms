from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect,HttpResponseNotAllowed
from django.core.files.storage import FileSystemStorage
from django.conf import settings

from .forms import UserForm

from datetime import datetime

userForm = UserForm() 

def index(request: HttpRequest):
    return render(request, "django_form.html", {"form": userForm})

def Show(request: HttpRequest):
    
    if request.method == "POST":
        
        userform = UserForm(request.POST)
        print(request.POST)
        
        if userform.is_valid():
            name = userform.cleaned_data["name"]
            surname = userform.cleaned_data["surname"]
            num1 = userform.cleaned_data["num1"]
            num2 = userform.cleaned_data["num2"]
            age = userform.cleaned_data["age"]
            gender = userform.cleaned_data["gender"]
            email = userform.cleaned_data["email"]
            custom_range = range(num1, num2) 
            return render(request, "show_page.html",{"name":name,"surname":surname,"num1":num1,"num2":num2,"age":age,"gender":gender,"email":email,"django_range": custom_range})
        global userForm
        userForm = userform
        return redirect("simple_form")
    else:
        return HttpResponseNotAllowed(["POST",])