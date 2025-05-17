from django.shortcuts import render
from helps.forms import HelpForm
from .models import Help
# Create your views here.
def help_view(request):
    if request.method == "POST":
        form = HelpForm(request.POST)
        if form.is_valid():
            subject = form.cleaned_data['subject']
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            Help.objects.create(
                subject=form.cleaned_data['subject'],
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message'],
            )
            return render(request, "helps/success.html", {"name": name})
    else:
        form = HelpForm()
    return render(request, "helps/helps.html", {"form": form})