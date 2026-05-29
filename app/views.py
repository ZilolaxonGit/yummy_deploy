from django.shortcuts import render
from .models import Stats


def home_page(request):
    context = {
        'stats': Stats.objects.all()
    }
    return render(request, 'index.html', context)



def home_2(request):
    context = {
        'cars': Stats.objects.all()
    }
    return render(request, 'index2.html', context)