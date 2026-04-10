from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .forms import CustomRegisterForm, CustomLoginForm

def register_view(request):
    form = CustomRegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('notes:note_list')  # fixed
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    form = CustomLoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('notes:note_list')  # fixed
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('accounts:login')