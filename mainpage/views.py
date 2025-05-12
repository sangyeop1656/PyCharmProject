from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm

def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # 회원가입 후 자동 로그인
            return redirect('login')
    else:
        form = SignUpForm()

    return render(request, 'mainpage/signup.html', {'form': form})

def home(request):
    return render(request, 'mainpage/home.html')

def intro(request):
    return render(request, 'mainpage/intro.html')
