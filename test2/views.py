from django.shortcuts import render
from django.http import HttpResponse


def greeting(req):
    return HttpResponse(f'<h1> Hello , Developer </h1>')

# Create your views here.
