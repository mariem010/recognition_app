from django.shortcuts import render
# Create your views here.

def fleurs(request):
    return render(request, 'flowers/fleurs.html'
    ) 