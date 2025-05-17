# from django import forms
#
# class HelpForm(forms.Form):
# subject = forms.CharField(label="제목", max_length=200)
# name = forms.CharField(label="이름", max_length=100)
# email = forms.EmailField(label="이메일")
# message = forms.CharField(label="메시지", widget=forms.Textarea)
from django.forms import ModelForm
from .models import Help

class HelpForm(ModelForm):
    class Meta:
        model = Help
        fields = ['subject', 'name', 'email', 'message']
        labels = {
            'subject': '제목',
            'name': '이름',
            'email': '이메일',
            'message': '메시지',
        }