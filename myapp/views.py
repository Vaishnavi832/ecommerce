from django.shortcuts import render
from django.contrib.auth.decorators import login_required


# Create your views here.
def home(request):
    return render(request,'home.html')

@login_required
def main_home(request):
    return render(request, 'main_home.html')

def about_us(request):
    return render(request, 'about_us.html')

def help_center(request):
    return render(request, 'help.html')
