from django.shortcuts import render,redirect
from .models import Net
from .forms import Blockform
# Create your views here.

def home_page(requests):
    posts = Net.objects.filter(is_published=True)
    return render(requests,'home.html',{"info":posts})

def list_of_items(requests):
    return render(requests, 'home.html')

def create_info(request):
    if request.method == 'POST':
        form = Blockform(request.POST or None)
        if form.is_valid():
            form.save()
            return redirect('main_home')
    else:
        form = Blockform
    return render(request, 'creation/make_new.html', {'form': form})

