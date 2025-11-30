from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'mt-2 block w-full rounded-md bg-white/5 px-3.5 py-2 text-white outline-1 outline-white/10 placeholder-gray-500 focus:outline-2 focus:outline-indigo-500'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'mt-2 block w-full rounded-md bg-white/5 px-3.5 py-2 text-white outline-1 outline-white/10 placeholder-gray-500 focus:outline-2 focus:outline-indigo-500'
            }),
            'password1': forms.PasswordInput(attrs={
                'class': 'mt-2 block w-full rounded-md bg-white/5 px-3.5 py-2 text-white outline-1 outline-white/10 placeholder-gray-500 focus:outline-2 focus:outline-indigo-500'
            }),
            'password2': forms.PasswordInput(attrs={
                'class': 'mt-2 block w-full rounded-md bg-white/5 px-3.5 py-2 text-white outline-1 outline-white/10 placeholder-gray-500 focus:outline-2 focus:outline-indigo-500'
            }),
        }

