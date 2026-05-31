from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, World! Welcome to your Sales Dashboard.")

# Create your views here.
