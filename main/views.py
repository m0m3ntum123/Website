from django.shortcuts import render, redirect
from .forms import RegistrationForm

def home(request):
    return render(request, 'main/index.html')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('register_success')
    else:
        form = RegistrationForm()
    return render(request, 'main/register.html', {'form': form})

def register_success(request):
    return render(request, 'main/register_success.html')