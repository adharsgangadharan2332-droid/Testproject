from django.shortcuts import render
from .models import Place, Team

def index(request):
    result = Place.objects.all()  
    change = Team.objects.all()  

    return render(request, 'index.html', {
        'result': result,
        'change': change
    })
