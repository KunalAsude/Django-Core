from django.shortcuts import render
from django.http import HttpResponse

def greet(request):
    return HttpResponse("hello")


def home(request):
    return HttpResponse("this is the home page")

def learn_django(req,**kwargs):
    status=kwargs.get('Status','Not Allowed')
    return HttpResponse(f'<h1>Hello , Django - {status} </h1>')