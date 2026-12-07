# library_app/models.py

from django.db import models
from django.contrib.auth.models import User

# Represents a book in the library
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField()
    available = models.BooleanField(default=True)  # Can the book be borrowed?

    def __str__(self):
        return self.title

# Represents a book borrowed by a user
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    date_borrowed = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} booked {self.book.title}"
