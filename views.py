from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def image_display(request):
    return render(request,'image-display.html')