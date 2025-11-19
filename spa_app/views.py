from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'spa_app/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    return render(request, 'spa_app/dashboard.html')

def home_redirect(request):
    return redirect('login')

def home(request):
    return render(request, 'spa_app/home.html')

def clients_page(request):
    return render(request, 'spa_app/clients.html')

def appointments_page(request):
    # For now, let's use some dummy data
    appointments = [
        {'id': 1, 'client': 'John Doe', 'service': 'Massage', 'date': '2025-11-20', 'time': '10:00 AM'},
        {'id': 2, 'client': 'Jane Smith', 'service': 'Facial', 'date': '2025-11-21', 'time': '2:00 PM'},
        {'id': 3, 'client': 'Mark Lee', 'service': 'Nail Spa', 'date': '2025-11-22', 'time': '11:30 AM'},
    ]
    return render(request, 'spa_app/appointments.html', {'appointments': appointments})


