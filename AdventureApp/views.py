from django.shortcuts import render

# Create your views here.
def landing(request):
    context = {}
    return render(request, 'AdventureApp/landing.html', context)

def home(request):
    context = {}
    return render(request, 'AdventureApp/home.html', context)

def about(request):
    context = {}    
    return render(request, 'AdventureApp/about.html', context)

def contact(request):
    context = {}
    return render(request, 'AdventureApp/contact.html', context) 