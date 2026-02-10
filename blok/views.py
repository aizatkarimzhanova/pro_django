from django.shortcuts import render
from django.http import HttpResponse

def hello_world_view(request):
    if request.method == "GET":
        return HttpResponse("Hello World")
    
def name(request):
    if request.method == "GET":
        return HttpResponse("<strong> Aizat </strong>")
    