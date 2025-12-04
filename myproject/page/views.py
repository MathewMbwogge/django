from django.shortcuts import render
from django.http import HttpResponse
def about(request):
    return render(request, "pages/abc.html")
    #return HttpResponse("Hello from  about us pages")

def contact(request):
   return HttpResponse("How to Contact Us") 

def home(request):
    return HttpResponse("Home Page: Everything at a Glance")

# Create your views here.
