from django.shortcuts import render
from .forms import TableForm
from django.views.generic import ListView, DetailView
from . import models

# Create your views here.
def home(request):
    return render(request, 'main/home.html')

def portfolio(request):
    return render(request, 'main/portfolio.html')

def contacts(request):
    return render(request, 'main/contacts.html')

def applications(request):
    if request.method=='POST':
        form=TableForm(request.POST)
        form.save()
    form=TableForm()
    context={'form': form}
    return render(request, 'main/applications.html', context)

class Applications(ListView):
    model = models.Table
    template_name = 'main/listapps.html'
    context_object_name = 'list'