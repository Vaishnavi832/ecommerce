# Create your views here.
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from .forms import RegisterForm,LoginForm,ProfileUpdateForm,AddressForm
from .models import Account
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required



# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()

            Account.objects.create(
                user=user,
                full_name=user.username,
                email=user.email,
                phone=form.cleaned_data['phone']
            )

            messages.success(request, 'Account created successfully')
            return redirect('login')
        else:
            messages.error(request, 'Please correct the errors below')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('profile')  # profile page
            else:
                messages.error(request, 'Invalid username or password')
    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


# def logout_view(request):
#     logout(request)
#     return redirect('home')

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)
            messages.success(request, 'Password changed successfully')
            return redirect('profile')
        else:
            messages.error(request, 'Please correct the error below')
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, 'accounts/change_password.html', {'form': form})

# @login_required
# def profile_view(request):
#     profile = Account.objects.get(user=request.user)
#     addresses = Account.objects.filter(user=request.user)
#     return render(request, 'accounts/profile.html', {'profile': profile,'addresses': addresses
#     })
@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')

def update_profile_view(request):
    profile = Account.objects.get(user=request.user)
    form = ProfileUpdateForm(instance=profile)
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    return render(request, 'accounts/edit_profile.html', {'form': form}) 

@login_required
def add_address(request):
    profile = Account.objects.get(user=request.user)

    if request.method == 'POST':
        form = AddressForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = AddressForm(instance=profile)

    return render(request, 'accounts/address.html', {'form': form})
