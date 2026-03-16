from django.shortcuts import render
from django.http import HttpResponse

def home (request):
    return render(request, 'recipes/home.html')
# Create your views here.
def contact_view (request):
    return render(request, 'temp/temp.html')

def about_view (request):
    return HttpResponse('About')