from django.shortcuts import render

def home(request):
    return render(request, 'mainpage/home.html')
def intro(request):
    return render(request, 'mainpage/intro.html')