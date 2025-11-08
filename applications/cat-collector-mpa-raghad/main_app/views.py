from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    print("Hey you hit the home route!!!")
    return HttpResponse('<h1>Hello ᓚᘏᗢ</h1>')

def about(request):
   return render(request, 'about.html')