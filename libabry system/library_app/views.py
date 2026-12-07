# library_app/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from .models import Book, Booking

# Landing page
def home(request):
    return render(request, 'home.html')

# User registration
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

# User login
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# User logout
def user_logout(request):
    logout(request)
    return redirect('home')

# Display user's borrowed books
@login_required
def dashboard(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {'bookings': bookings})

# Show list of books
@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

# Show details and booking option
@login_required
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST' and book.available:
        Booking.objects.create(user=request.user, book=book)
        book.available = False
        book.save()
        return redirect('dashboard')
    return render(request, 'book_detail.html', {'book': book})
