from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import IntegrityError
from .models import CustomUser

def home(request):
    """Home page view"""
    return render(request, 'reg/home.html')

def register_view(request):
    """Registration view - without using forms.py"""
    if request.method == 'POST':
        # Get data directly from request.POST
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        
        # Validation
        errors = []
        
        if not username:
            errors.append('Username is required')
        elif len(username) < 3:
            errors.append('Username must be at least 3 characters long')
            
        if not email:
            errors.append('Email is required')
        elif '@' not in email:
            errors.append('Please enter a valid email address')
            
        if not password:
            errors.append('Password is required')
        elif len(password) < 6:
            errors.append('Password must be at least 6 characters long')
            
        if password != confirm_password:
            errors.append('Passwords do not match')
        
        # If there are errors, show them
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'reg/register.html', {
                'username': username,
                'email': email,
                'first_name': first_name,
                'last_name': last_name,
                'phone': phone,
            })
        
        # Try to create the user
        try:
            user = CustomUser(
                username=username,
                email=email,
                first_name=first_name,
                last_name=last_name,
                phone=phone
            )
            user.set_password(password)  # Hash the password
            user.save()
            
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
            
        except IntegrityError:
            messages.error(request, 'Username or email already exists')
            return render(request, 'reg/register.html', {
                'username': username,
                'email': email,
                'first_name': first_name,
                'last_name': last_name,
                'phone': phone,
            })
    
    return render(request, 'reg/register.html')

def login_view(request):
    """Login view - without using forms.py"""
    if request.method == 'POST':
        # Get data directly from request.POST
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        
        # Validation
        if not username or not password:
            messages.error(request, 'Please provide both username and password')
            return render(request, 'reg/login.html', {'username': username})
        
        # Try to authenticate
        try:
            user = CustomUser.objects.get(username=username)
            
            if user.check_password(password):
                if user.is_active:
                    # Store user info in session
                    request.session['user_id'] = user.id
                    request.session['username'] = user.username
                    request.session['email'] = user.email
                    
                    # Update last login
                    user.update_last_login()
                    
                    messages.success(request, f'Welcome back, {user.username}!')
                    return redirect('dashboard')
                else:
                    messages.error(request, 'Your account is inactive')
            else:
                messages.error(request, 'Invalid username or password')
                
        except CustomUser.DoesNotExist:
            messages.error(request, 'Invalid username or password')
        
        return render(request, 'reg/login.html', {'username': username})
    
    return render(request, 'reg/login.html')

def dashboard_view(request):
    """Dashboard view - only accessible to logged-in users"""
    user_id = request.session.get('user_id')
    
    if not user_id:
        messages.warning(request, 'Please login to access the dashboard')
        return redirect('login')
    
    try:
        user = CustomUser.objects.get(id=user_id)
        return render(request, 'reg/dashboard.html', {'user': user})
    except CustomUser.DoesNotExist:
        messages.error(request, 'User not found')
        return redirect('login')

def logout_view(request):
    """Logout view"""
    request.session.flush()  # Clear all session data
    messages.success(request, 'You have been logged out successfully')
    return redirect('home')
