from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', )

    username = forms.CharField(widget=forms.TextInput(attrs={
        "placeholder": "Enter your username",
        "class": "w-100 p-2 rounded-4 border-0"
        }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        "placeholder": "Enter your email",
        "class": "w-100 p-2 rounded-4 border-0"
        }))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": "Enter your password",
        "class": "w-100 p-2 rounded-4 border-0"
        }))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": "Confirm your password",
        "class": "w-100 p-2 rounded-4 border-0"
        }))

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        "placeholder": "Enter your username",
        "class": "w-100 p-2 rounded-4 border-0"
        }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": "Enter your password",
        "class": "w-100 p-2 rounded-4 border-0"
        }))