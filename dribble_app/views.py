
from django.shortcuts import render

def home(request):
    return render(request, 'dribble_app/index.html')
