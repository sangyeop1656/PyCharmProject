from django.shortcuts import render
from contacts.models import Contact
from django.shortcuts import render, redirect, get_object_or_404
# Create your views here.
def index(request):
    contacts = Contact.objects.all().order_by('pub_date')
    context = {'contacts': contacts}
    return render(request, 'contacts/index.html', context)

def add_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone_number = request.POST.get('phone_number')
        email = request.POST.get('email')
        memo = request.POST.get('memo')

        Contact.objects.create(
            name=name,
            phone_number=phone_number,
            email=email,
            memo=memo,
        )
        return redirect('contacts:index')
    return render(request, 'contacts/add_contact.html')

def detail(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    context = {'contact': contact}
    return render(request, 'contacts/detail.html', context)

def delete_contact(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    if request.method == 'POST':
        contact.delete()
        return redirect('contacts:index')
    return redirect('contacts:detail', contact_id=contact.id)

def edit_contact(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    if request.method == 'POST':
        contact.name = request.POST['name']
        contact.phone_number = request.POST['phone_number']
        contact.email = request.POST.get('email', '')
        contact.memo = request.POST.get('memo', '')
        contact.save()
        return redirect('contacts:detail', contact_id=contact.id)
    context = {'contact': contact}
    return render(request, 'contacts/edit_contact.html', context)