from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from mainpage.forms import SignUpForm

def intro(request):
    return render(request, 'mainpage/intro.html')

@login_required
def home(request):
    return render(request, 'mainpage/home.html')

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'mainpage/signup.html', {'form': form})
