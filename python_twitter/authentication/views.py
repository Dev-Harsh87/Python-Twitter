from django.shortcuts import redirect, render
from .forms import RegistrationForm
from django.contrib.auth import login, logout, authenticate


# Create your views here.

def login_view(request):
    return render(request, 'authentication/login.html',)

def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1']) # this will hash the password for security
            form.save()
         #   login(request, user) # log the user in after successful registration
            return redirect('login') # redirect to login page after registration
    else:
        form = RegistrationForm()
    return render(request, 'authentication/register.html' , {'form': form})


def logout_view(request):
    return render(request, 'authentication/logout.html')
