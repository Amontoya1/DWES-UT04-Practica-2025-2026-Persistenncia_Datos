from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from .forms import RegisterForm

User = get_user_model()

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            login(request, user)
            return redirect('profile')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

class Login(LoginView):
    template_name = 'accounts/login.html'

@login_required
def profile(request):
    return render(request, 'accounts/profile.html')

@login_required
def users_list(request):
    return render(request, 'accounts/users_list.html', {
        'users': User.objects.all()
    })
