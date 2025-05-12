from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class SignUpForm(UserCreationForm):
    username = forms.CharField(label="학번", max_length=20)
    first_name = forms.CharField(label="이름", max_length=30)
    password1 = forms.CharField(label="비밀번호", widget=forms.PasswordInput)
    password2 = forms.CharField(label="비밀번호 확인", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'password1', 'password2')

# ✅ 로그인 라벨 변경용 폼 추가
class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(label="학번", widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': '학번을 입력하세요'
    }))
    password = forms.CharField(label="비밀번호", widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': '비밀번호를 입력하세요'
    }))
