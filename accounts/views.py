from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from .models import User
from django.conf import settings
from .forms import SignupForm, LoginForm, ResetPasswordForm, ForgotPasswordForm
import logging
import urllib.parse
import secrets
# Create your views here.

def sign_up_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'accounts/parts/sign.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            try:
                user = User.objects.get(username=username)
                if user.check_password(password):
                    request.session['user_id'] = user.username
                    request.session['user_role'] = user.role
                    messages.success(request, 'Login successful.')
                    return redirect('available_jobs')
                else:
                    messages.error(request, 'Invalid password.')
            except User.DoesNotExist:
                messages.error(request, 'Invalid username.')
    else:
        form = LoginForm()
    return render(request, 'accounts/parts/login.html', {'form': form})

def logout_view(request):
    request.session.flush()
    messages.success(request, 'Logged out successfully.')
    return redirect('login')



def forgot_password_view(request):
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            try:
                user = User.objects.get(email=email)
                
                # FORCE hex token - bypass model method
                token = secrets.token_hex(32)
                user.reset_token = token
                user.save()
                
                reset_url = request.build_absolute_uri(f'/reset-password/{token}/')
                
                send_mail(
                    'Password Reset - JobGate',
                    f'Click this link: {reset_url}',
                    settings.DEFAULT_FROM_EMAIL,
                    [email],
                    fail_silently=False,
                )
                
                messages.success(request, 'Reset link sent! Check console.')
                return redirect('login')
                
            except User.DoesNotExist:
                messages.error(request, 'No user found.')
    else:
        form = ForgotPasswordForm()
    
    return render(request, 'accounts/parts/forgot_password.html', {'form': form})


def reset_password_view(request, token):
    # Decode URL-encoded token (handles %3D which is =)
    decoded_token = urllib.parse.unquote(token)
    print(f"DEBUG: Raw token = '{token}'")
    print(f"DEBUG: Decoded token = '{decoded_token}'")
    
    # Try both exact and decoded
    user = User.objects.filter(reset_token=token).first() or \
           User.objects.filter(reset_token=decoded_token).first()
    
    if not user:
        messages.error(request, 'Invalid or expired reset link.')
        return redirect('login')
    
    print(f"DEBUG: User found = {user.username}")
    
    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data['password1']
            user.set_password(new_password)
            user.reset_token = None
            user.save()
            messages.success(request, 'Password reset successfully!')
            return redirect('login')
    else:
        form = ResetPasswordForm()
    
    return render(request, 'accounts/parts/reset_password.html', {'form': form})


def home_view(request):
    return render(request, 'accounts/parts/home.html')

def about_view(request):
    return render(request, 'accounts/parts/about.html')