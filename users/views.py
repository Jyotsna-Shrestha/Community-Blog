from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from django.contrib.auth import logout

def signup(request):
    if request.method =="POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users:login')
    else:
        form = SignUpForm()
    
    return render(request, 'users/signup.html', {'form': form})

@login_required
def logout_handler(request):
    logout(request)
    return redirect('home')